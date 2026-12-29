import subprocess,os,tempfile,pathlib
main=str(pathlib.Path(__file__).parent.parent/'main.js')
cases=[(b'',b''),(b'one\n',b'one\n'),(b'one',b'one\n'),(b'a\nb\nc\n',b'c\nb\na\n'),(b'a\n\n',b'\na\n'),(b'\n',b'\n'),(b'a\r\nb\r\n',b'b\r\na\r\n'),('héllo\nwörld\n'.encode(),'wörld\nhéllo\n'.encode()),(b'\n\n',b'\n\n'),(b'0\n',b'0\n')]
for inp,exp in cases:
 with tempfile.NamedTemporaryFile(delete=False) as f: f.write(inp); p=f.name
 out=subprocess.run(['node',main,p],capture_output=True); os.unlink(p)
 assert out.stdout==exp,(inp,out.stdout,exp)
print('ALL TESTS PASS',len(cases))
