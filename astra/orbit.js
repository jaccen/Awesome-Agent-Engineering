// A projected trefoil. Sort the surface strips by depth to keep the crossings opaque.
(() => {
  const canvas = document.querySelector('#orbit');
  const ctx = canvas.getContext('2d');
  const {sin, cos, PI} = Math, tau = 2 * PI;
  function draw() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h || !ctx) return;
    const ratio = Math.min(devicePixelRatio || 1, 2);
    canvas.width = w * ratio;
    canvas.height = h * ratio;
    ctx.scale(ratio,ratio);
    ctx.translate(w * .52, h * .51);
    ctx.scale(h/300,h/300);
    let seed = 3;
    const rand = () => (seed = seed * 16807 % 2147483647) / 2147483647;
    for(let i=0;i<450;i++) {
      ctx.fillStyle = 'rgba(44,130,255,'+rand() * .48+')';
      const r = rand() * 1.5;
      ctx.fillRect(rand()*850-425,rand()*320-160,r,r);
    }
    for(const [a,b,tilt] of [[342,99,-.21],[262,122,.24],[394,119,-.31],[236,134,-.54]]) {
      ctx.save();
      ctx.rotate(tilt);
      ctx.strokeStyle = '#528fff50';
      ctx.lineWidth = .78;
      if(a === 262) ctx.setLineDash([3,5]);
      ctx.beginPath(); ctx.ellipse(0,0,a,b,0,0,tau); ctx.stroke();
      for(let j=0;j<5;j++){
        const t=rand()*tau;
        ctx.beginPath();ctx.arc(a*cos(t),b*sin(t),rand()*3+.9,0,tau);
        ctx.fillStyle='#2687ffae';ctx.fill();
      }
      ctx.restore();
    }
    for(const [x,y] of [[-260,-66],[-332,83],[231,66],[278,-71],[-188,113]]) {
      ctx.fillStyle='#488effb0';
      ctx.fillRect(x-5,y,11,1);ctx.fillRect(x,y-5,1,11);
    }
    const track = t => {
      const u = sin(t)+2*sin(2*t), v = cos(t)-2*cos(2*t);
      return [u*.88+v*.475, v*.88-u*.475, -1.23*sin(3*t)];
    };
    const strips=[], steps=360, lines=72;
    function section(t) {
      const [x,y,z]=track(t), [a,b,c]=track(t+.001);
      const theta=Math.atan2(b-y,a-x), phi=Math.atan2(c-z,Math.hypot(a-x,b-y));
      const row=[];
      for(let j=0;j<=lines;j++) {
        const q=tau*j/lines + t*2;
        const r=.81+.09*sin(3*t+1);
        const nx=-sin(theta)*cos(q)-cos(theta)*sin(phi)*sin(q);
        const ny=cos(theta)*cos(q)-sin(theta)*sin(phi)*sin(q);
        const nz=cos(phi)*sin(q);
        row.push({x:(x+r*nx)*56,y:(y+r*ny)*36+7,z:z+r*nz, light:.58*nz-.62*ny-.38*nx});
      }
      return row;
    }
    let prev = section(0);
    for(let i=1;i<=steps;i++) {
      const next=section(tau*i/steps);
      for(let j=0;j<lines;j++) {
        const a=prev[j],b=next[j],c=next[j+1],d=prev[j+1];
        if((b.x-a.x)*(d.y-a.y)>(b.y-a.y)*(d.x-a.x)) continue;
        strips.push({a,b,c,d,z:a.z+b.z+c.z+d.z,i,j});
      }
      prev=next;
    }
    strips.sort((a,b)=>a.z-b.z);
    for(const {a,b,c,d,i,j} of strips) {
      const glow=Math.max(0,a.light);
      const hue=227-29*glow-9*sin(i*.052);
      const lum=49+33*glow*glow+4*a.z+4*sin(j*1.9);
      const color='hsl('+hue+' 100% '+lum+'%)';
      ctx.fillStyle=color;ctx.strokeStyle=color;ctx.lineWidth=1;
      ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.lineTo(c.x,c.y);ctx.lineTo(d.x,d.y);
      ctx.closePath();ctx.stroke();ctx.fill();
      ctx.strokeStyle=j%3?'#d7fcff9c':'#fff';ctx.lineWidth=j%3?.68:1;
      ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(b.x,b.y);ctx.stroke();
      if(i%3===0) {
        ctx.strokeStyle='#e3faff80';ctx.lineWidth=.6;
        ctx.beginPath();ctx.moveTo(a.x,a.y);ctx.lineTo(d.x,d.y);ctx.stroke();
      }
      if(rand()>.94) {ctx.fillStyle='#fff';ctx.fillRect(a.x-1,a.y-1,2,2);}
    }
  }
  new ResizeObserver(draw).observe(canvas);
})();
