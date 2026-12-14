"""Create original geometric PNG icons without external image dependencies."""
import struct
import zlib
from pathlib import Path
root=Path(__file__).resolve().parents[1]/'soc_login_review/static'
root.mkdir(parents=True,exist_ok=True)

def png(size):
    pixels=[]
    for y in range(size):
        row=bytearray()
        for x in range(size):
            u=x/size;v=y/size
            color=(20,40,55,255)
            if .18<u<.58 and .18<v<.82: color=(79,199,171,255)
            if .25<u<.51 and .25<v<.75: color=(20,40,55,255)
            if .51<u<.84 and .46<v<.54:color=(245,247,250,255)
            if abs(v-(.5+abs(u-.73)))<.045 and .7<u<.88:color=(245,247,250,255)
            row.extend(color)
        pixels.append(b'\x00'+row)
    def chunk(kind,data):return struct.pack('!I',len(data))+kind+data+struct.pack('!I',zlib.crc32(kind+data)&0xffffffff)
    return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('!IIBBBBB',size,size,8,6,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(pixels)))+chunk(b'IEND',b'')
for name,size in [('appIcon.png',36),('appIcon_2x.png',72),('appIconAlt.png',36),('appIconAlt_2x.png',72)]:
    (root/name).write_bytes(png(size))
print('Original app icons generated: 36x36 and 72x72.')

