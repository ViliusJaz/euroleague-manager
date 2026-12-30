"""tiny html -> lines of text; table cells joined by | ; links kept as text<<href>> when asked"""
from html.parser import HTMLParser
import sys,re
class X(HTMLParser):
    def __init__(s,links=False): super().__init__(convert_charrefs=True); s.o=[];s.skip=0;s.links=links;s.h=None
    def handle_starttag(s,t,a):
        if t in('script','style','svg','noscript'): s.skip+=1
        elif t in('tr','div','li','p','h1','h2','h3','h4','br','section','table','a') and not s.cell: s.o.append('\n')
        if t in('td','th'): s.cell=True
        if t=='a' and s.links: s.h=dict(a).get('href')
    def handle_endtag(s,t):
        if t in('script','style','svg','noscript'): s.skip=max(0,s.skip-1)
        elif t in('td','th'): s.o.append(' | ');s.cell=False
        elif t in('tr','p','li','h1','h2','h3'): s.o.append('\n')
        elif t=='a' and s.links and s.h: s.o.append(f'<<{s.h}>>');s.h=None
    cell=False
    def handle_data(s,d):
        if not s.skip: s.o.append(re.sub(r'\s+',' ',d))
def text(h,links=False):
    x=X(links);x.feed(h);return '\n'.join(l for l in (re.sub(r' +',' ',l).strip() for l in ''.join(x.o).split('\n')) if l)
if __name__=='__main__':
    s=open(sys.argv[1]).read();i=s.find('<h1');t=text(s[i:] if i>0 else s,len(sys.argv)>4);print(t[int(sys.argv[2]):int(sys.argv[3])])
