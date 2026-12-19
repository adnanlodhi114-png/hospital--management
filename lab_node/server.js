const http=require('http');
const {MongoClient}=require('mongodb');
let col;
MongoClient.connect('mongodb://127.0.0.1:27017').then(c=>{col=c.db('lab_db').collection('lab_tests');console.log('Mongo connected');});
http.createServer(async(req,res)=>{
  res.setHeader('Content-Type','application/json');
  if(req.url==='/api/lab'&&req.method==='GET'){
    const data=await col.find().toArray();
    res.end(JSON.stringify({module:'Lab',technology:'Node.js',database:'MongoDB',count:data.length,data}));
  } else if(req.url==='/api/lab'&&req.method==='POST'){
    let b='';req.on('data',d=>b+=d);req.on('end',async()=>{
      await col.insertOne(JSON.parse(b));res.end(JSON.stringify({status:'created'}));});
  } else {res.statusCode=404;res.end('{}');}
}).listen(3001,()=>console.log('Lab service on 3001'));
