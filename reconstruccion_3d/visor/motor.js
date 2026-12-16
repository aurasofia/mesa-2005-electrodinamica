/* Integración ortográfica sobre el cilindro de datos, sin bibliotecas.
   Longitudes en mm. A es un módulo lineal muestreado con paso h en zeta y rho.
   El mismo integrador de rayos produce las láminas y la visualización HTML. */
(function(global){
'use strict';
function muestra(D,r,z){
    let a=r/D.h, b=(z+1.6)/D.h;
    if (a<0 || b<0 || b>D.nz-1+1e-7 || a>D.nr-1) return NaN;
    const j=Math.min(D.nz-2,Math.floor(b)),i=Math.min(D.nr-2,Math.floor(a));
    const v=b-j,u=a-i, k=j*D.nr+i, m=k+D.nr, f=D.a;
    // No se interpola a través del interior desconocido del alambre.
    return (1-v)*((1-u)*f[k]+u*f[k+1])+v*((1-u)*f[m]+u*f[m+1]);
}
function dibujar(D,pal,cfg){
    const {w,h,phi,theta,R,modo,iso,corte,paso,zoom,plano,ganancia}=cfg;
    const img=new Uint8ClampedArray(w*h*4);
    const au=phi*Math.PI/180, el=theta*Math.PI/180;
    const C=Math.cos(el),S=Math.sin(el),co=Math.cos(au),si=Math.sin(au);
    const campo=cfg.campo, inf=campo?0:-3, ran=campo?3.5:3;
    const escala=(modo==='xy'?Math.min(w,h)*.425/R:modo==='xz'||modo==='yz'?
         Math.min(w*.42/R,h*.358/2.4):Math.min(w*.435/R,h*.395/(R*Math.abs(S)+2.4*C)))*zoom;
    const fondo=[8,22,36];
    const pasoS=paso/(Math.max(.1,Math.abs(S)));
    // El límite sobre dl también rige las vistas rasantes.
    const dl=Math.min(pasoS,2*paso);
    let nHits=0;
    function crom(v){return Math.max(0,Math.min(255,Math.round((Math.log10(Math.max(v,1e-15))-inf)*255/ran)))}
    // La misma extinción por mm en ambas vistas conserva la señal débil del vacío.
    const opacity=new Float32Array(256);
    for(let j=0;j<256;j++){
        const t=j/255, ext=campo?1.22*t**3.8:2.9*(.88*t**10.5+.12*t**3);
        opacity[j]=1-Math.exp(-ganancia*dl*ext);
    }
    for(let yy=0;yy<h;yy++){
        const v=(h*.5-yy-.5)/escala;
        for(let xx=0;xx<w;xx++){
            const u=(xx+.5-w*.5)/escala, idx=(yy*w+xx)*4;
            let red=0, green=0,blue=0,tau=1;
            if(modo==='xy'||modo==='xz'||modo==='yz'){
                const xy=modo==='xy', z=xy?plano:.8+v;
                if(Math.abs(u)<=R && (xy?Math.abs(v)<=R:z>=-1.6&&z<=3.2)){
                    const r=xy?Math.sqrt(u*u+v*v):Math.hypot(u,plano);
                    const g=muestra(D,r,z);
                    if(Number.isFinite(g)){
                        const id=crom(g)*3; red=pal[id];green=pal[id+1];blue=pal[id+2];tau=0;
                    } else {red=145;green=163;blue=181;tau=0}
                }
            }else if(Math.abs(u)<R){
                const T=Math.sqrt(R*R-u*u);
                let a=-Infinity,b=Infinity;
                // Se intersecan dos rangos: radio <= R y -1,6 <= zeta <= 3,2.
                if(C>1e-7){a=(-T+v*S)/C;b=(T+v*S)/C;}
                else if(Math.abs(v)>T)continue;
                if(Math.abs(S)>1e-7){
                    const f=(-2.4-v*C)/S, l=(2.4-v*C)/S;
                    a=Math.max(a,Math.min(f,l)); b=Math.min(b,Math.max(f,l));
                } else if(Math.abs(v)>2.4)continue;
                if(corte){ // Semicilindro Y >= 0, fijo en el laboratorio.
                    const base=u*co-v*S*si, dir=C*si;
                    if(Math.abs(dir)<1e-8){if(base<0) b=a-1}
                    else if(dir>0)a=Math.max(a,-base/dir);else b=Math.min(b,-base/dir);
                }
                if(b>a){
                    const count=Math.ceil((b-a)/dl), step=(b-a)/count;
                    let maxval=0, last=NaN;
                    for(let j=0;j<=(modo==='iso'?count:count-1);j++){
                        const s=b-step*(modo==='iso'?j:j+.5);
                        const t=s*C-v*S,z=.8+s*S+v*C, r=Math.sqrt(u*u+t*t);
                        const g=muestra(D,r,z);
                        if(!Number.isFinite(g)){last=NaN;continue}
                        if(modo==='mip'){maxval=Math.max(maxval,g);continue}
                        if(modo==='iso'){
                            if((g-iso)*(last-iso)<=0 && g!==last){
                                // Primer cruce interpolado. No se cierran superficies en las fronteras.
                                const lam=(iso-g)/(last-g),tz=t+lam*step*C,zz=z+lam*step*S;
                                const rr=Math.sqrt(u*u+tz*tz), dh=D.h;
                                const dr=muestra(D,rr+dh,zz)-muestra(D,Math.max(rr-dh,0),zz);
                                const dz=muestra(D,rr,zz+dh)-muestra(D,rr,zz-dh);
                                let nx=dr*u/(rr||1),ny=dr*tz/(rr||1),nz=dz;
                                if(!Number.isFinite(dr+dz)){nx=0;ny=0;nz=1}
                                let norm=Math.hypot(nx,ny,nz)||1;
                                if(ny*C+nz*S<0)norm=-norm;
                                nx/=norm;ny/=norm;nz/=norm;
                                const side=ny*C+nz*S, top=nz*C-ny*S;
                                const li=Math.max(0,-.46*nx+.56*top+.69*side);
                                const spec=Math.pow(Math.max(0,-.23*nx+.28*top+.93*side),25);
                                const shade=.30+.68*li+.15*(1-side)**2;
                                const ix=crom(iso)*3;
                                red=shade*pal[ix]+spec*75;green=shade*pal[ix+1]+spec*83;blue=shade*pal[ix+2]+spec*87;
                                tau=0;nHits++;break;
                            }
                            last=g;continue;
                        }
                        const k=crom(g),id=k*3,opacity0=opacity[k]*step/dl,weight=tau*opacity0;
                        red+=weight*pal[id];green+=weight*pal[id+1];blue+=weight*pal[id+2];
                        tau*=1-opacity0;
                        if(tau<.002)break;
                    }
                    if(modo==='mip'){
                        const id=crom(maxval)*3;
                        red=pal[id];green=pal[id+1];blue=pal[id+2];tau=0;
                    }
                }
            }
            img[idx]=red+tau*fondo[0];img[idx+1]=green+tau*fondo[1];img[idx+2]=blue+tau*fondo[2];img[idx+3]=255;
        }
    }
    return {img,escala,nHits};
}
global.Mesa3D={muestra,dibujar};
})(typeof window==='undefined'?globalThis:window);
