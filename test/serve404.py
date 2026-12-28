# a server that behaves like the usual hosts: an unknown address gets 404.html, with status 404. python3 test/serve404.py 8160 [folder]
import http.server,os,sys
os.chdir(sys.argv[2] if len(sys.argv)>2 else '/home/claude/work/home/site')
class H(http.server.SimpleHTTPRequestHandler):
    def send_error(self,code,*a,**k):
        if code!=404:return super().send_error(code,*a,**k)
        b=open('404.html','rb').read();self.send_response(404);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(b)));self.end_headers();self.command!='HEAD' and self.wfile.write(b)
    def log_message(self,*a):pass
http.server.ThreadingHTTPServer(('',int(sys.argv[1])),H).serve_forever()
