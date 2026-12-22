"""Parse a harmless authored email and packet fixture. No network traffic is sent."""
import struct, socket, ipaddress, hashlib, csv, json, re
from datetime import datetime, timezone
from pathlib import Path
from email import policy
from email.parser import BytesParser
ROOT=Path(__file__).resolve().parents[1]
def checksum(b):
    if len(b)%2:b+=b'\0'
    total=sum(struct.unpack('!%dH'%(len(b)//2),b))
    total=(total&0xffff)+(total>>16);total=(total&0xffff)+(total>>16)
    return (~total)&0xffff
def ipv4(src,dst,proto,payload,ident):
    header=struct.pack('!BBHHHBBH4s4s',0x45,0,20+len(payload),ident,0,64,proto,0,socket.inet_aton(src),socket.inet_aton(dst))
    return header[:10]+struct.pack('!H',checksum(header))+header[12:]+payload
def udp(src,dst,sport,dport,payload):
    header=struct.pack('!HHHH',sport,dport,8+len(payload),0)
    return ipv4(src,dst,17,header+payload,1)
def tcp(src,dst,sport,dport,flags,seq,ack=0):
    header=struct.pack('!HHIIBBHHH',sport,dport,seq,ack,0x50,flags,8192,0,0)
    pseudo=socket.inet_aton(src)+socket.inet_aton(dst)+struct.pack('!BBH',0,6,len(header))
    header=header[:16]+struct.pack('!H',checksum(pseudo+header))+header[18:]
    return ipv4(src,dst,6,header,2)
def fixture():
    """Write an original synthetic DLT_RAW classic PCAP (not a live capture)."""
    src='192.0.2.33'; resolver='192.0.2.53'; dst='203.0.113.17'
    qname=b'\x0dinvoice-check\x07example\x00'; question=qname+struct.pack('!HH',1,1)
    query=struct.pack('!6H',0x1111,0x0100,1,0,0,0)+question
    answer=struct.pack('!6H',0x1111,0x8180,1,1,0,0)+question+b'\xc0\x0c'+struct.pack('!HHIH',1,1,60,4)+socket.inet_aton(dst)
    packets=[udp(src,resolver,54000,53,query),udp(resolver,src,53,54000,answer),
             tcp(src,dst,49000,443,2,100),tcp(dst,src,443,49000,18,200,101),
             tcp(src,dst,49000,443,16,101,201)]
    times=[datetime(2026,12,1,10,4,3,tzinfo=timezone.utc).timestamp()+0.1*i for i in range(2)]+[datetime(2026,12,1,10,6,2,tzinfo=timezone.utc).timestamp()+0.1*i for i in range(3)]
    raw=struct.pack('<IHHIIII',0xa1b2c3d4,2,4,0,0,65535,101)
    for t,p in zip(times,packets):raw+=struct.pack('<IIII',int(t),int((t-int(t))*1e6),len(p),len(p))+p
    return raw

def parse_pcap(raw):
    """Minimal parser for this exercise's classic little-endian raw IPv4 PCAP.
    Not a general production packet dissector; deliberately rejects other link types.
    """
    if len(raw)<24:raise ValueError('Truncated PCAP')
    magic,major,minor,_,_,_,link=struct.unpack_from('<IHHIIII',raw)
    if magic!=0xa1b2c3d4 or (major,minor,link)!=(2,4,101):raise ValueError('Unsupported PCAP type')
    pos=24;rows=[]
    while pos<len(raw):
        if pos+16>len(raw):raise ValueError('Truncated record')
        sec,usec,caplen,wire=struct.unpack_from('<IIII',raw,pos);pos+=16
        p=raw[pos:pos+caplen];pos+=caplen
        if len(p)!=caplen or caplen!=wire or len(p)<20 or p[0]!=0x45:raise ValueError('Unsupported packet')
        proto=p[9];src=str(ipaddress.IPv4Address(p[12:16]));dst=str(ipaddress.IPv4Address(p[16:20]))
        sport,dport=struct.unpack_from('!HH',p,20)
        record={'packet':len(rows)+1,'utc':datetime.fromtimestamp(sec+usec/1e6,timezone.utc).isoformat(),
                'src':src,'dst':dst,'sport':sport,'dport':dport,'protocol':'UDP' if proto==17 else 'TCP','detail':''}
        if proto==17 and (sport==53 or dport==53):
            payload=p[28:];_,flags,questions,answers,_,_=struct.unpack_from('!6H',payload)
            labels=[];i=12
            while payload[i]:
                n=payload[i];i+=1;labels.append(payload[i:i+n].decode('ascii'));i+=n
            name='.'.join(labels)
            record['detail']='DNS response '+name+' -> '+str(ipaddress.IPv4Address(payload[-4:])) if flags&0x8000 and answers else 'DNS query '+name
        elif proto==6:
            flags=p[33]
            record['detail']={2:'SYN',18:'SYN-ACK',16:'ACK'}.get(flags,f'flags={flags}')
        rows.append(record)
    return rows
def parse_email(raw):
    m=BytesParser(policy=policy.default).parsebytes(raw)
    links=[];attachments=[]
    for part in m.walk():
        if part.get_content_disposition()=='attachment':
            data=part.get_payload(decode=True)
            attachments.append({'name':part.get_filename(),'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest()})
        elif part.get_content_type()=='text/plain':links.extend(re.findall(r'https?://[^\s]+',part.get_content()))
    return {'from':str(m['From']),'reply_to':str(m['Reply-To']),'message_id':str(m['Message-ID']),
            'authentication_results':str(m['Authentication-Results']),'urls':links,'attachments':attachments,'message_sha256':hashlib.sha256(raw).hexdigest()}
def main():
    raw=fixture();pcap=ROOT/'evidence'/'synthetic-packets.pcap';pcap.write_bytes(raw)
    packets=parse_pcap(raw)
    email=parse_email((ROOT/'data'/'suspicious-message.eml').read_bytes())
    with (ROOT/'reports'/'packet-summary.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(packets[0]));w.writeheader();w.writerows(packets)
    iocs=[{'type':'domain','value':'invoice-check.example','evidence':'EML URL; PCAP packets 1–2','confidence':'High fixture linkage, not threat intel'},
          {'type':'IP','value':'203.0.113.17','evidence':'PCAP packets 2–5','confidence':'High fixture linkage; documentation address'},
          {'type':'SHA-256','value':email['attachments'][0]['sha256'],'evidence':'Harmless attachment parsed from EML','confidence':'Hash verified; not malware'}]
    with (ROOT/'reports'/'ioc-register.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(iocs[0]));w.writeheader();w.writerows(iocs)
    report={'scope':'Authored synthetic email and raw IPv4 packet fixture; actual parsing and hash calculation, no live capture, no malicious sample',
            'email':email,'packet_count':len(packets),'packets':packets,'pcap_sha256':hashlib.sha256(raw).hexdigest()}
    (ROOT/'reports'/'evidence-analysis.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
if __name__=='__main__':main()
