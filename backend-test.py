"""Run with python backend-test.py; creates a disposable localhost database."""
import json,os,subprocess,sys,tempfile,time,urllib.request,urllib.error,http.cookiejar
from pathlib import Path
ROOT=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as td:
 origin="http://127.0.0.1:18780"; env=dict(os.environ,BLACKED_DB=str(Path(td)/"test.sqlite3"),BLACKED_ORIGIN=origin,BLACKED_DEV="1")
 # Create test administrator without putting any production credential in the repo.
 setup="import backend;backend.init();\nwith backend.db() as c:backend.create_user(c,'test_admin','test-only-password-123','admin')"
 subprocess.run([sys.executable,"-c",setup],cwd=ROOT,env=env,check=True)
 server=subprocess.Popen([sys.executable,str(ROOT/"backend.py"),"--port","18780"],env=env,stdout=subprocess.DEVNULL)
 def client():return urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
 def call(c,path,method="GET",body=None,origin_override=None):
  headers={"Accept":"application/json"}
  if method!="GET":headers.update({"Content-Type":"application/json","Origin":origin_override or origin})
  req=urllib.request.Request(origin+path,data=json.dumps(body).encode() if body is not None else None,method=method,headers=headers)
  try:
   with c.open(req,timeout=8) as r:return r.status,json.loads(r.read()),dict(r.headers)
  except urllib.error.HTTPError as e:return e.code,json.loads(e.read()),dict(e.headers)
 def expect(result,status):
  assert result[0]==status,result;return result[1]
 try:
  for _ in range(50):
   try:expect(call(client(),"/api/session"),200);break
   except OSError:time.sleep(.1)
  a,b,admin=client(),client(),client()
  assert expect(call(a,"/api/session"),200)["user"] is None
  assert len(expect(call(a,"/api/catalog"),200)["products"])==14
  p={"username":"test_user","password":"test-only-password-123"}
  result=call(a,"/api/register","POST",p);assert expect(result,200)["user"]["role"]=="customer";assert "HttpOnly" in result[2]["Set-Cookie"]
  expect(call(a,"/api/admin"),403)
  expect(call(a,"/api/state","PUT",{"revision":0,"data":{}},origin_override="https://wrong.example"),403)
  d=expect(call(a,"/api/state"),200);assert d["revision"]==0
  d["data"]["profile"]={"name":"Example","collection":"Women"};d["data"]["cart"]=[{"id":"everyday","size":"M","qty":2}]
  assert expect(call(a,"/api/state","PUT",d),200)["revision"]==1
  assert expect(call(a,"/api/state"),200)["data"]["profile"]["name"]=="Example"
  expect(call(a,"/api/state","PUT",d),409)
  expect(call(b,"/api/state"),401)
  expect(call(b,"/api/register","POST",{"username":"second_user","password":"test-only-password-456"}),200)
  assert expect(call(b,"/api/state"),200)["data"]["profile"]["name"]==""
  order=expect(call(a,"/api/enquiries","POST",{"cart":d["data"]["cart"]}),201);assert order["total"]==3780
  expect(call(a,"/api/enquiries","POST",{"cart":[{"id":"everyday","size":"M","qty":99}]}),409)
  expect(call(admin,"/api/login","POST",{"username":"test_admin","password":"test-only-password-123"}),200)
  adm=expect(call(admin,"/api/admin"),200);assert adm["counts"]["enquiries"]==1
  expect(call(admin,"/api/admin/product","PUT",{"id":"everyday","name":"Everyday Test","price":1200,"stock":5}),200)
  assert expect(call(a,"/api/catalog"),200)["products"][0]["price"]==1200
  expect(call(admin,"/api/admin/enquiry","PUT",{"id":order["id"],"status":"reviewing"}),200)
  expect(call(a,"/api/logout","POST",{}),200);expect(call(a,"/api/state"),401)
  expect(call(a,"/api/login","POST",p),200)
  expect(call(a,"/api/account","DELETE",{"password":"wrong-password-123"}),403)
  expect(call(a,"/api/account","DELETE",{"password":p["password"]}),200)
  expect(call(a,"/api/session"),200)
  assert expect(call(admin,"/api/admin"),200)["counts"]["enquiries"]==0
  expect(call(a,"/backend.py"),404)
  expect(call(a,"/catalog.json"),404)
  print("PASS: catalogue, registration, login, HttpOnly cookie, authorization, CSRF origin, state revision, data isolation, enquiry prices/stock, admin edits, status, logout, deletion, private files.")
 finally:server.terminate();server.wait(timeout=5)
