'use strict';
const test=require('node:test'),assert=require('node:assert/strict');
const {createDecipheriv,pbkdf2Sync,createHash}=require('node:crypto');
const html=require('node:fs').readFileSync('index.html','utf8');
const scripts=[...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(x=>x[1]);
const core=new Function('globalThis',scripts[0]+';return BNS')({crypto,isSecureContext:true});
const pass='가상 테스트만 사용하는 긴 암호문구 · 2026';
const data=new TextEncoder().encode('현근 이름 대신 합성 데이터: 🧪\nbytes');
test('HTML scripts compile and CSP hashes match exactly',()=>{
  for(const s of scripts){new Function(s);assert.ok(html.includes('sha256-'+createHash('sha256').update(s).digest('base64')));}
});
test('ciphertext round trip and independent Node interoperability',async()=>{
  const box=Buffer.from(await core.seal(data,pass));
  assert.deepEqual(await core.open(box,pass),data);
  const k=pbkdf2Sync(pass,box.subarray(4,20),600000,32,'sha256');
  const d=createDecipheriv('aes-256-gcm',k,box.subarray(20,32));
  d.setAAD(box.subarray(0,32));d.setAuthTag(box.subarray(-16));
  assert.deepEqual(Buffer.concat([d.update(box.subarray(32,-16)),d.final()]),Buffer.from(data));
});
test('same plaintext and password produce different salt and IV',async()=>{
  const a=await core.seal(data,pass),b=await core.seal(data,pass);
  assert.notDeepEqual(a.slice(4,20),b.slice(4,20));assert.notDeepEqual(a.slice(20,32),b.slice(20,32));
});
test('wrong phrase, tampered header and tampered payload rejected',async()=>{
  const box=await core.seal(data,pass);
  await assert.rejects(core.open(box,pass+'different'),/손상/);
  for(const i of [4,20,32,box.length-1]){const copy=box.slice();copy[i]^=1;await assert.rejects(core.open(copy,pass),/손상/);}
  await assert.rejects(core.open(box.slice(1),pass),/지원/);
});
test('enforces secure context and input bounds',async()=>{
  const insecure=new Function('globalThis',scripts[0]+';return BNS')({crypto,isSecureContext:false});
  await assert.rejects(insecure.seal(data,pass),/HTTPS/);
  await assert.rejects(core.seal(data,'short'),/16/);
  await assert.rejects(core.seal(new Uint8Array(core.LIMIT+1),pass),/16 MiB/);
  await assert.rejects(core.seal(new Uint8Array(),pass),/1바이트/);
});
test('unique sampling exhausts each of six ordered pairs exactly once',()=>{
  const seen=new Set();
  for(let a=0;a<3;a++)for(let b=0;b<2;b++){
    const draws=[a,b];const r=core.sample(1,3,2,true,false,()=>draws.shift());
    assert.equal(r.bits,Math.log2(6));seen.add(r.values.join(','));
  }
  assert.equal(seen.size,6);
});
test('sparse large range, sorted entropy, unsafe endpoints and count',()=>{
  assert.deepEqual(core.sample(1,2**32,2,true,true,n=>n-1).values,[2**32-1,2**32]);
  assert.equal(core.sample(1,3,3,true,true,()=>0).bits,0);
  assert.equal(core.sample(1,4,2,false,true,()=>0).bits,null);
  assert.throws(()=>core.sample(0,2**32,1,false,false,()=>0));
  assert.throws(()=>core.sample(1,4,5,true,false,()=>0));
  assert.throws(()=>core.sample(0,Number.MAX_SAFE_INTEGER+1,2,true,false,()=>0));
});
