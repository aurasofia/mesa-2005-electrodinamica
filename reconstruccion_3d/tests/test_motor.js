/* Pruebas puramente numéricas del motor. Ejecutar con node tests/test_motor.js */
'use strict';
const assert = require('node:assert/strict');
const path = require('node:path'), fs = require('node:fs');
const base = path.resolve(__dirname,'..');
require('../visor/motor.js');
const body=fs.readFileSync(path.join(base,'Mesa_3D_interactivo.html'),'utf8');
const start=body.indexOf('const job='),stop=body.indexOf(';\n',start);
assert.ok(start>=0 && stop>start);
const job=JSON.parse(body.slice(start+'const job='.length,stop));
const datos={};
for(const [key,value] of Object.entries(job.campos)){
    const buf=Buffer.from(value,'base64');
    const a=new Float32Array(buf.buffer,buf.byteOffset,buf.length/4);
    assert.equal(a.length,job.grid.nz*job.grid.nr);
    datos[key]={...job.grid,a};
}
const {muestra,dibujar}=globalThis.Mesa3D;
const {Hf,Hi,Hv,Sr,Sd,Sv,Sdv,Ei}=datos;
assert.equal(Object.keys(datos).length,12);
assert.ok(Math.abs(muestra(Hf,0,0)-104.825223)<.0001);
assert.ok(Math.abs(muestra(Hi,0,0)-224.397711)<.0001);
assert.ok(Math.abs(muestra(Hv,0,0)-17.309654)<.0001);
assert.ok(Number.isNaN(muestra(Hf,5,0)) && Number.isNaN(muestra(Ei,5,0)));
assert.ok(Number.isNaN(muestra(Hi,22,0)) && Number.isNaN(muestra(Hf,0,5)));
// En ζ intermedios se interpola el módulo de la tabla de visualización de 0,02 mm.
assert.ok(Math.abs(muestra(Sr,0,-.17)-(.998684500+.998422315)/2)<1e-6);
assert.ok(Math.abs(muestra(Sd,0,-.13)-(.572483392+.572570262)/2)<1e-6);
assert.ok(muestra(Sv,0,0)<.017 && muestra(Sdv,0,0)<.016);
const options={w:180,h:118,phi:-60,theta:25,R:10,modo:'vol',iso:160,corte:false,
               paso:.04,zoom:1,plano:0,ganancia:1,campo:true};
function render(d,params){
    const p={...options,...params}, out=dibujar(d,p.campo?job.h:job.s,p);
    assert.equal(out.img.length,4*p.w*p.h);
    assert.ok(out.img.some((v,i)=>i%4!==3 && v!==[8,22,36][i%4]),Object.keys(datos).find(k=>datos[k]===d)+" "+p.modo);
    return out;
}
const a=render(Hf),b=render(Hi);
assert.equal(a.escala,b.escala);
assert.notDeepEqual(a.img,b.img);
assert.deepEqual(b.img,render(Hi,{phi:25}).img);
assert.notDeepEqual(b.img,render(Hi,{theta:-25}).img);
assert.notDeepEqual(render(Hi,{corte:true}).img,render(Hi,{corte:true,phi:90}).img);
for(const d of [Hf,Hi,Hv,Sr,Sd,Sv,Sdv]){
    const campo=[Hf,Hi,Hv].includes(d), p={campo,R:campo?10:4};
    for(const modo of ['mip','xy','vol'])render(d,{...p,modo});
    assert.deepEqual(render(d,{...p,modo:'xz'}).img,render(d,{...p,modo:'yz'}).img);
    if([Hf,Hi,Sr,Sd].includes(d))assert.ok(render(d,{...p,modo:'iso',iso:campo?160:.5}).nHits>0);
}
console.log('OK · 12 matrices, máscara, muestras, perspectiva, simetría, planos, proyección, volumen e isosuperficies.');
