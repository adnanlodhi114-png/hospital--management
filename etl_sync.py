import requests, subprocess, json, psycopg
from datetime import datetime
conn=psycopg.connect(host="127.0.0.1",dbname="central_repository",user="central",password="central123")
cur=conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS central_records(id SERIAL PRIMARY KEY, source TEXT, module TEXT, record_id TEXT, data JSONB, synced_at TIMESTAMP)")
cur.execute("DELETE FROM central_records")
total=0
for mod in ["patient","disease","opd","emergency","lab","billing","payments"]:
    r=requests.get(f"http://127.0.0.1:8000/api/{mod}/",timeout=10).json()
    for row in r["data"]:
        cur.execute("INSERT INTO central_records(source,module,record_id,data,synced_at) VALUES(%s,%s,%s,%s,%s)",("Django-Python",mod,str(row.get("id","")),json.dumps(row),datetime.now())); total+=1
    print(mod, r["count"])
for tbl in ["doctor","patient","appoinment","prescription"]:
    out=subprocess.check_output(["mysql","-u","phpuser","-pphp123","-B","hospital","-e",f"SELECT * FROM {tbl}"],text=True)
    lines=out.strip().split("\n")
    if len(lines)<2: print("legacy",tbl,0); continue
    head=lines[0].split("\t")
    for line in lines[1:]:
        row=dict(zip(head,line.split("\t")))
        cur.execute("INSERT INTO central_records(source,module,record_id,data,synced_at) VALUES(%s,%s,%s,%s,%s)",("Legacy-PHP-MySQL",tbl,str(list(row.values())[0]),json.dumps(row),datetime.now())); total+=1
    print("legacy",tbl,len(lines)-1)

for src,mod,url in [("Java-SpringBoot","opd","http://127.0.0.1:8081/api/opd"),("Node-MongoDB","lab","http://127.0.0.1:3001/api/lab"),("Flask-SQLite","pharmacy","http://127.0.0.1:5000/api/pharmacy")]:
    try:
        r=requests.get(url,timeout=10).json()
        for row in r["data"]:
            cur.execute("INSERT INTO central_records(source,module,record_id,data,synced_at) VALUES(%s,%s,%s,%s,%s)",(src,mod,str(row.get("id",row.get("_id",""))),json.dumps(row),datetime.now())); total+=1
        print(src,mod,r["count"])
    except Exception as e: print(src,"FAILED",e)
conn.commit()
print("TOTAL central records:",total)
