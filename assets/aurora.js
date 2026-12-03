// Aurora background: curtains of northern light hanging from the top of a section (after the shadcn.io Aurora background).
// Each curtain's lower edge waves on slow noise, fine vertical rays gather in its folds, and the colour runs from the edge
// (brightest) up to the tips. One WebGL canvas per section, drawn behind the content; the section's own CSS background is
// the night sky. Without WebGL the section keeps its CSS fallback (the ::before/::after streaks).
//
// Use: <section data-aurora> … </section>   options (all optional):
//   data-aurora-colors="#7a8cff,#4f66fc,#3d52e8"   edge → middle → tips
//   data-aurora-height=".55"    where the curtain edge sits, 0 = top, 1 = bottom
//   data-aurora-intensity=".8"   data-aurora-speed="1"   data-aurora-layers="2"   data-aurora-x=".5" (centre of the light, 0–1)
(() => {
  const VERT = `#version 300 es
in vec2 p; void main(){ gl_Position = vec4(p, 0., 1.); }`;
  const FRAG = `#version 300 es
precision highp float;
uniform vec2 res; uniform float t; uniform vec3 c0, c1, c2;
uniform float height, intensity, layers, cx;
out vec4 o;
// 2D simplex noise (Ashima Arts, MIT)
vec3 m289(vec3 x){ return x - floor(x * (1. / 289.)) * 289.; }
vec2 m289(vec2 x){ return x - floor(x * (1. / 289.)) * 289.; }
vec3 perm(vec3 x){ return m289(((x * 34.) + 1.) * x); }
float sn(vec2 v){
  const vec4 C = vec4(.211324865405187, .366025403784439, -.577350269189626, .024390243902439);
  vec2 i = floor(v + dot(v, C.yy)); vec2 x0 = v - i + dot(i, C.xx);
  vec2 i1 = (x0.x > x0.y) ? vec2(1., 0.) : vec2(0., 1.);
  vec4 x12 = x0.xyxy + C.xxzz; x12.xy -= i1; i = m289(i);
  vec3 p = perm(perm(i.y + vec3(0., i1.y, 1.)) + i.x + vec3(0., i1.x, 1.));
  vec3 m = max(.5 - vec3(dot(x0, x0), dot(x12.xy, x12.xy), dot(x12.zw, x12.zw)), 0.); m = m * m; m = m * m;
  vec3 x = 2. * fract(p * C.www) - 1.; vec3 h = abs(x) - .5; vec3 ox = floor(x + .5); vec3 a0 = x - ox;
  m *= 1.79284291400159 - .85373472095314 * (a0 * a0 + h * h);
  vec3 g; g.x = a0.x * x0.x + h.x * x0.y; g.yz = a0.yz * x12.xz + h.yz * x12.yw;
  return 130. * dot(m, g);
}
vec3 ramp(float k){ return k < .5 ? mix(c0, c1, k * 2.) : mix(c1, c2, k * 2. - 1.); }
void main(){
  vec2 uv = gl_FragCoord.xy / res;               // 0,0 bottom-left
  float asp = res.x / res.y;
  float x = uv.x * asp, down = 1. - uv.y;        // down: 0 at the top edge, 1 at the bottom
  vec3 col = vec3(0.); float a = 0.;
  for (int i = 0; i < 3; i++) {
    float fi = float(i); if (fi >= layers) break;
    float s = t * (.035 + fi * .012);
    // the curtain's lower edge: two octaves of slow noise, so it folds and drifts
    float fold = sn(vec2(x * .9 + fi * 7.3, s)) * .6 + sn(vec2(x * 2.3 - fi * 3.1, s * 1.7 + 4.)) * .4;
    float edge = height + fold * (.13 + fi * .03) - fi * .08;
    float d = edge - down;                       // > 0 above the edge (inside the curtain)
    // light: a sharp, bright lower edge that thins out toward the tips
    float body = d > 0. ? exp(-d / (.38 + fi * .1)) * smoothstep(0., .035, d) * 1.15 + exp(-d / .05) * .35 : exp(d / .05) * .5;
    // vertical rays: fine stripes that bend with the folds and flicker slowly
    float rx = x + fold * .35 + fi * 1.7;
    float fine = smoothstep(-.3, .9, sn(vec2(rx * 34., s * 2.5 + down * .4)));
    float wide = smoothstep(-.6, .8, sn(vec2(rx * 5., s * 1.3 - fi)));
    float rays = .25 + .75 * mix(fine, 1., .35) * wide;
    // soft horizontal falloff around the centre of the light, so the band's edges stay quiet
    float side = smoothstep(1.2, .1, abs(uv.x - cx) * 1.5);
    float k = body * rays * side * (1. - fi * .28);
    col += ramp(clamp(d / .5, 0., 1.)) * k;
    a += k;
  }
  col *= intensity; a = clamp(a * intensity, 0., 1.);
  o = vec4(col, a);                               // premultiplied: adds light over the section background
}`;

  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const hex = h => { h = h.trim().replace('#', ''); if (h.length === 3) h = [...h].map(c => c + c).join(''); const n = parseInt(h, 16); return [(n >> 16 & 255) / 255, (n >> 8 & 255) / 255, (n & 255) / 255]; };
  const scenes = [];

  const mount = el => {
    const canvas = document.createElement('canvas');
    canvas.className = 'aurora-canvas'; canvas.setAttribute('aria-hidden', 'true');
    const gl = canvas.getContext('webgl2', { premultipliedAlpha: true, alpha: true, antialias: false });
    if (!gl) return;                               // keep the CSS fallback
    const sh = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
    const prog = gl.createProgram();
    gl.attachShader(prog, sh(gl.VERTEX_SHADER, VERT)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FRAG)); gl.linkProgram(prog);
    if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
    gl.useProgram(prog);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(prog, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    const U = n => gl.getUniformLocation(prog, n);
    const d = el.dataset, cols = (d.auroraColors || '#7a8cff,#4f66fc,#3d52e8').split(',').map(hex);
    gl.uniform3fv(U('c0'), cols[0]); gl.uniform3fv(U('c1'), cols[1] || cols[0]); gl.uniform3fv(U('c2'), cols[2] || cols[1] || cols[0]);
    gl.uniform1f(U('height'), +(d.auroraHeight || .55)); gl.uniform1f(U('intensity'), +(d.auroraIntensity || .8));
    gl.uniform1f(U('layers'), +(d.auroraLayers || 2)); gl.uniform1f(U('cx'), +(d.auroraX || .5));
    const uRes = U('res'), uT = U('t'), speed = +(d.auroraSpeed || 1);
    el.prepend(canvas); el.classList.add('has-aurora');
    const sc = { el, canvas, gl, visible: false, w: 0, h: 0, draw(time) {
      // half resolution: the light is soft, so this costs a quarter of the pixels with no visible loss
      const r = el.getBoundingClientRect(), dpr = Math.min(devicePixelRatio || 1, 2) * .5;
      const w = Math.max(1, Math.round(r.width * dpr)), h = Math.max(1, Math.round(r.height * dpr));
      if (w !== this.w || h !== this.h) { canvas.width = this.w = w; canvas.height = this.h = h; gl.viewport(0, 0, w, h); gl.uniform2f(uRes, w, h); }
      gl.uniform1f(uT, time * speed); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); gl.drawArrays(gl.TRIANGLES, 0, 3);
    } };
    scenes.push(sc);
    new IntersectionObserver(([e]) => { sc.visible = e.isIntersecting; if (sc.visible) { sc.draw(now()); kick(); } }, { rootMargin: '100px' }).observe(el);
  };

  // one shared frame loop; it runs only while a scene is on screen and the tab is visible, and holds a still frame with reduced motion
  const t0 = performance.now(), now = () => reduce.matches ? 40 : (performance.now() - t0) / 1000 + 40;
  let raf = 0;
  const loop = () => { raf = 0; const on = scenes.filter(s => s.visible); if (!on.length || document.hidden) return; on.forEach(s => s.draw(now())); if (!reduce.matches) raf = requestAnimationFrame(loop); };
  const kick = () => { if (!raf) raf = requestAnimationFrame(loop); };
  document.addEventListener('visibilitychange', kick);
  addEventListener('resize', () => { scenes.filter(s => s.visible).forEach(s => s.draw(now())); });

  const css = document.createElement('style');
  css.textContent = '.has-aurora{position:relative;isolation:isolate}.has-aurora::before,.has-aurora::after{display:none!important}.aurora-canvas{position:absolute;inset:0;width:100%;height:100%;z-index:-1;pointer-events:none;display:block}';
  document.head.appendChild(css);
  document.querySelectorAll('[data-aurora]').forEach(mount);
})();
