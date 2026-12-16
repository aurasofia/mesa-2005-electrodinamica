// Adaptador opcional para producir las láminas de alta resolución con Node.
'use strict';
const fs=require('fs');
require('./motor.js');
const ruta=process.argv[2], job=JSON.parse(fs.readFileSync(ruta+'/trabajo.json','utf8'));
for(const c of job.frames){
    const data=new Float32Array(fs.readFileSync(ruta+'/'+c.key+'.f32').buffer);
    const {img,escala,nHits}=Mesa3D.dibujar({...job.grid,a:data},c.campo?job.h:job.s,c);
    console.log(c.name,escala.toFixed(4),nHits);
    fs.writeFileSync(ruta+'/'+c.name+'.rgba',img);
}
