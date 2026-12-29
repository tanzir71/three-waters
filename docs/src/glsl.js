// Every surface in the game goes through light() and air(). That is the whole trick: one sun, one canopy map, one haze, for everything.
// Colours are display colours from start to end (no linear step, no float targets): cheap on small graphics chips and easy to paint by eye.
export const COMMON = /* glsl */`
precision highp float; precision highp sampler2DShadow;
uniform vec3 eye, sunDir, sunCol, skyCol, hazeNear, hazeFar; uniform vec2 res; uniform float T, solar, wet, haze, hazeLow, openCover, mirrored, mirrorY, dustiness;
uniform vec3 shift; uniform vec4 oth4[12]; uniform int nOth;   // shift: added to a place before it is looked up in any noise, so that nothing changes when the game moves you to the next map. oth4: x, z, turn and size of everything else that stands on the ground
uniform sampler2D noiseT, coverT; uniform sampler2DShadow sunT, carT; uniform mat4 sunM, carM, carInv; uniform vec3 coverBox;
#define sat(x) clamp(x, 0., 1.)
#define ss smoothstep
float N(vec2 p){ return textureLod(noiseT, p/256., 0.).r; }
float N2(vec2 p){ return N(p)*.62 + N(p*2.17 + 19.)*.38; }
float lum(vec3 c){ return dot(c, vec3(.3, .58, .12)); }
float bell(float x){ return exp(-x*x); }
vec3 honey(){ return sunCol; }

// how much canopy is overhead: the trees seen from above, blurred. Cheap, soft, and it gives every forest its dark floor and bright gaps
float cover(vec3 p, float up){
  vec2 q = (p.xz - coverBox.xy)/coverBox.z*.5 + .5; float f = 1. - ss(.40, .49, max(abs(q.x - .5), abs(q.y - .5)));
  float a = textureLod(coverT, q, 1.6).r*.38 + textureLod(coverT, q, 3.6).r*.62; return mix(openCover, a, f)*(1. - ss(2., 11., up));
}
// direct sun: one still shadow map for the place, one tiny live one for the vehicle, and drifting gaps in the cloud
float beam(vec3 p){
  vec3 q = (sunM*vec4(p, 1.)).xyz*.5 + .5; q.z -= .0011; vec2 r = vec2(.00052, .00023); float k = texture(sunT, q)*.28;
  k += (texture(sunT, q + vec3(r, 0.)) + texture(sunT, q - vec3(r, 0.)) + texture(sunT, q + vec3(-r.y, r.x, 0.)) + texture(sunT, q + vec3(r.y, -r.x, 0.)))*.18;
  k = mix(k, .62 - .5*openCover, ss(.40, .49, max(abs(q.x - .5), abs(q.y - .5))));
  vec3 c = (carM*vec4(p, 1.)).xyz*.5 + .5; if(all(lessThan(abs(c - .5), vec3(.49)))){ c.z -= .004; k *= .25*(texture(carT, c + vec3(.0012, .0007, 0.)) + texture(carT, c - vec3(.0012, .0007, 0.)) + texture(carT, c + vec3(-.0007, .0012, 0.)) + texture(carT, c + vec3(.0007, -.0012, 0.))); }
  return k*solar*(.66 + .48*N((p.xz + shift.xz)*.045 + T*.02));
}
// the dark patch a hull leaves on the water, and shade inside the boat
uniform vec4 hull, wlA, wlB; uniform vec2 wlR;   // hull: half beam, half length, gunwale height, draught. wl: the outline of the hull where it meets the water, eight half breadths from wlR.x (back) to wlR.y (front)
float hbAt(float z){ float u = clamp((z - wlR.x)/(wlR.y - wlR.x), 0., 1.)*7.; int i = int(min(u, 6.)); float f = u - float(i), a = i < 4 ? wlA[i] : wlB[i - 4], b = i + 1 < 4 ? wlA[i + 1] : wlB[i - 3]; return mix(a, b, f); }
float hullD(vec3 q){ float e = max(wlR.x - q.z, q.z - wlR.y); float x = abs(q.x) - hbAt(q.z); return e > 0. ? length(vec2(max(x, 0.), e)) : x; }
float contact(vec3 p){ vec3 q = (carInv*vec4(p, 1.)).xyz; float c = 1. - .62*exp(-max(0., hullD(q))*2.6)*ss(1.2, 0., q.y);
  for(int i = 0; i < nOth; i++){ vec4 o = oth4[i]; vec2 e = p.xz - o.xy; float z = o.w; if(dot(e, e) > z*z*1.4) continue; float sn = sin(o.z), cs = cos(o.z); e = vec2(e.x*cs - e.y*sn, e.x*sn + e.y*cs); float r = length(max(abs(e) - vec2(.12, .40)*z, 0.)); c *= 1. - .55*exp(-r*2.4); } return c; }

uniform vec4 gapAt;   // x, z, radius, how much: the sun finds a gap in the cliff. Shuvolong fall lies in the shade of its own rock
vec3 light(vec3 c, vec3 p, vec3 n, float up, float ao, float leaf, out float b){
  float k = cover(p, up); b = beam(p); float open = gapAt.w > 0. ? gapAt.w*ss(gapAt.z, gapAt.z*.35, distance(p.xz, gapAt.xy) + 6.*(N(p.xz*.35 + p.y*.25) - .5)) : 0.; if(open > 0.){ b = max(b, open*solar*(.62 + .4*N(p.xz*.21 + p.y*.17 + T*.02))); k *= 1. - .7*open; } vec3 w = p + shift; float gap = N(w.xz*.11 + w.y*.06) - .5; vec3 v = normalize(p - eye);
  vec3 amb = skyCol*(1.10 - .74*k + .16*gap); amb.g *= 1. + .035*k; amb.b *= 1. + .05*k;            // shade leans green and blue
  float nl = dot(n, sunDir); nl = mix(nl, nl*.45 + .55, open); vec3 lit = c*amb*(.70 + .30*n.y)*ao;
  lit += b*sunCol*(c*(leaf > 0. ? .35 + .65*sat(nl*.5 + .5) : sat(nl*1.15 + .08))*.86 + .018*ao);
  lit += b*leaf*c*vec3(.95, .86, .22)*(.16 + .95*pow(sat(dot(v, sunDir)), 3.));                          // light through the leaf
  return lit;
}
uniform vec4 storm;   // a shower far away: heading, half width, how strong, seconds
float stormAt(float a0){ float da = abs(mod(a0 - storm.x + 9.4247780, 6.2831853) - 3.1415927); return ss(storm.y*1.45, storm.y*.30, da); }
vec3 air(vec3 c, vec3 p){
  vec3 d = p - eye; float r = length(d); vec3 v = d/max(r, .01); float s = sat(dot(v, sunDir)); float drift = N2((p.xz + shift.xz)*.018 + vec2(T*.10, -T*.05));
  float low = exp(-max(0., p.y - mirrorY + .5)*.20)*hazeLow; float m = haze*(.72 + .56*drift) + low*(.0035 + .009*ss(.4, .8, drift));
  float a = 1. - exp(-max(0., r - 3.)*m); vec3 h = mix(hazeNear, hazeFar, ss(18., 190., r)); h += solar*sunCol*(pow(s, 5.)*.30 + pow(s, 32.)*.22)*(1. - hazeNear*.6); if(storm.z > .01) h *= mix(vec3(1.), vec3(.60, .65, .70), stormAt(atan(v.x, v.z))*storm.z*ss(150., 900., r));
  return mix(c, h, a);
}`;

export const SKYF = /* glsl */`
uniform sampler2D skyT; uniform float sunAz, skyGain, mist, glow; uniform vec3 skyTone;
vec3 skyAt(vec3 d, float lod){ float a0 = atan(d.x, d.z), az = a0 - sunAz; vec3 c = textureLod(skyT, vec2(az/6.2831853 + .5, .5 + asin(clamp(d.y, -1., 1.))/3.14159265), lod).rgb*skyGain*skyTone; { float l = dot(c, vec3(.3, .59, .11)), s = .5 + .5*cos(az), low = 1. - ss(.0, .55, d.y); c = mix(c, l*mix(vec3(1.02, 1.0, .965), vec3(1.115, 1.012, .845), s*(.35 + .65*low)), glow*(.55 + .45*max(s, low))); }
  if(storm.z > .01){ vec2 h2 = normalize(d.xz + 1e-5); float n = N(h2*3.4 + vec2(d.y*5. + storm.w*.008, 3.))*.52 + N(h2*8.5 + vec2(1., d.y*12. - storm.w*.011))*.30 + N(h2*21. + d.y*27.)*.18, in_ = stormAt(a0 + .5*(n - .5)), el = max(d.y, 0.), top = .20 + .20*ss(.0, 1., in_) + .16*(n - .5), cloud = ss(top + .13, top - .10, el), rain = ss(.16, .0, el)*(.6 + .8*N(h2*44. + el*4.)); vec3 g = mix(vec3(.33, .39, .45)*(.72 + .62*n), hazeFar*vec3(.70, .74, .78), sat(rain)*.62); c = mix(c, g, ss(0., .8, in_)*cloud*storm.z*.92); }
  return mix(c, hazeFar*.96, mist); }`;

// ground() is shared by the land and by the road's outer edge, so the seam between them cannot be seen
export const GROUND = /* glsl */`
uniform sampler2D maskT, gA, gB, gC, gAn, gCn, gS; uniform vec3 mA, mB, mC, mS, tA, tB, tC, tS; uniform float extent, cropKind, rockAt; uniform vec3 beach; uniform vec4 dam; uniform vec2 rim; uniform float low;   // low: how far the lake has fallen. beach: how high the shore ground reaches, how wet, ripples. dam: x, z, how much lower the river is
float levelAt(vec2 p){ return dam.w > .5 && (p.y > dam.y || (p.x < -380. && p.y > 2700.) || (p.x < -270. && p.y > 3285.)) ? dam.z : 0.; }
vec3 scan(sampler2D t, vec3 mean, vec2 p){ vec2 q = mat2(.80, .60, -.60, .80)*p; float k = ss(.35, .65, N(p*.23)); return mix(texture(t, p*.31).rgb, texture(t, q*.197 + .37).rgb, k)/mean; }
struct Gnd { vec3 c; vec3 n; float rough; float damp; };
Gnd ground(vec3 p, vec3 n0){
  Gnd g; vec2 q = p.xz + shift.xz; vec4 m = texture(maskT, p.xz/extent*.5 + .5); float slope = 1. - n0.y; float a = N2(q*.21), b = N(q*1.7), c = N(q*7.), hw = p.y - levelAt(p.xz);   // m: b fields, g forest, r wet
  vec3 A = scan(gA, mA, q)*tA, B = scan(gB, mB, q*.8)*tB; float k = ss(.32, .68, m.g*1.1 + .55*(a - .5) + .20*(b - .5)); g.c = mix(B, A, k);
  vec3 na = texture(gAn, q*.31).rgb; vec2 s = (na.gb - .5)*vec2(1.1, 1.1); g.rough = na.r;
  if(cropKind > 0.){ float t = ss(.36, .5, m.b + .12*(a - .5))*ss(beach.x*.9, beach.x*1.1, hw); vec2 f = p.xz/vec2(26., 17.); vec2 id = floor(f + .12*a), e = abs(fract(f + .12*a) - .5); float bund = ss(.47, .485, max(e.x, e.y)); vec3 pc = mix(vec3(.30, .38, .12), vec3(.52, .46, .18), N(id*7.3))*(.80 + .4*b); g.c = mix(g.c, mix(pc, tA*1.05, bund), t*.85); }
  if(slope > .03){ float r = ss(rockAt, rockAt + .16, slope + .13*(b - .5) + .10*(a - .5)); if(r > .001){ vec3 w = pow(abs(n0), vec3(4.)); w /= w.x + w.y + w.z; vec3 u = (p + shift)*.115; vec3 rc = (texture(gC, u.zy).rgb*w.x + texture(gC, u.xz).rgb*w.y + texture(gC, u.xy).rgb*w.z)/mC*tC; vec3 rn = texture(gCn, u.zy).rgb*w.x + texture(gCn, u.xz).rgb*w.y + texture(gCn, u.xy).rgb*w.z; rc *= .66 + .62*N(vec2((p.y + shift.y)*.55 + a*3., q.x*.03)); g.c = mix(g.c, rc, r); s = mix(s, (rn.gb - .5)*1.6, r); } }
  float dry = low*step(-1., levelAt(p.xz)), edge = hw - dry + .55*(a - .5)*beach.x + .22*(b - .5); float sh = ss(beach.x*1.08, beach.x*.72, edge); if(sh > .002){ vec3 S = scan(gS, mS, q*.9)*tS; float rip = sin(dot(p.xz, vec2(.9, .43))*5. + 5.*a + 2.*b)*beach.z*ss(.9, .2, hw); S *= 1. + .10*rip; float line = bell((hw - .42 - .22*(a - .5))/.05)*ss(.45, .7, N(q*2.7)); S = mix(S, S*vec3(.42, .38, .32), line*.6); if(dry > 0.) S *= 1. - .20*ss(.55, 1., sin(hw*17. + 1.6*a + .7*b))*ss(dry + .5, dry, hw)*ss(.1, .3, hw); g.c = mix(g.c, S, sh); s = mix(s, vec2(rip*.12) + (na.gb - .5)*.25, sh); }
  g.damp = max(wet*ss(.25, .8, m.r)*.6, ss(.62, .06, hw + .22*(a - .5))*beach.y); g.c *= .84 + .32*a; g.c *= mix(vec3(1.), vec3(.56, .58, .62), g.damp); g.n = normalize(n0 + vec3(s.x, 0., s.y)*.85*(1. - .8*g.damp)); g.c *= .90 + .20*c; return g;
}`;

const BICUBIC = /* glsl */`
uniform highp sampler2D heightT; uniform float cell, side;
float Hb(vec2 g){ vec2 p = clamp(g, 1., 1022.99); vec2 i = floor(p), f = p - i; vec2 f2 = f*f, f3 = f2*f; vec2 w0 = (1. - f)*(1. - f)*(1. - f)/6., w1 = (4. - 6.*f2 + 3.*f3)/6., w3 = f3/6., w2 = 1. - w0 - w1 - w3; vec2 a = w0 + w1, b = w2 + w3; vec2 u = i - 1. + w1/a, v = i + 1. + w3/b;
#define TT(x, y) textureLod(heightT, (vec2(x, y) + .5)/1025., 0.).r
  return a.y*(a.x*TT(u.x, u.y) + b.x*TT(v.x, u.y)) + b.y*(a.x*TT(u.x, v.y) + b.x*TT(v.x, v.y)); }`;
export const terrainV = BICUBIC + /* glsl */`
in vec3 inst; out vec3 wp;
void main(){ vec2 g = position.xz*inst.z; vec2 q = clamp(inst.xy + g, 0., 1024.); vec2 w = q*cell - side; float h = Hb(q); float lv = 0.; h += (N(w*.31 + shift.xz*.31) - .5)*.35*ss(.3, 2.2, h)*step(inst.z, 1.5); wp = vec3(w.x, h - position.y*inst.z*3.2, w.y); gl_Position = projectionMatrix*viewMatrix*vec4(wp, 1.); }`;
export const terrainF = BICUBIC + /* glsl */`
in vec3 wp; out vec4 frag; uniform vec3 farA;
float Hs(vec2 p){ return Hb((p + side)/cell); }
void main(){ if(mirrored > .5 && wp.y < mirrorY + .05) discard; if(wp.y < levelAt(wp.xz) - 1.5) discard; float d = distance(wp, eye); float e = max(1.6, d*.012); vec3 n = normalize(vec3(Hs(wp.xz - vec2(e, 0.)) - Hs(wp.xz + vec2(e, 0.)), 2.*e, Hs(wp.xz - vec2(0., e)) - Hs(wp.xz + vec2(0., e))));
  Gnd g = ground(wp, n); { float fo = texture(maskT, wp.xz/extent*.5 + .5).g*ss(420., 1050., d)*ss(1., 5., wp.y); vec2 q = wp.xz + shift.xz; g.c = mix(g.c, farA*(.55 + .75*N(q*.13)*(.6 + .8*N(q*.043))), fo); }   /* past the last tree the hills wear the colour of the forest */ float b; vec3 c = light(g.c, wp, g.n, 0., 1., 0., b); vec3 v = normalize(eye - wp); vec3 R = reflect(-v, g.n); float f = .03 + .97*pow(1. - sat(dot(v, g.n)), 5.); c = mix(c, skyAt(vec3(R.x, abs(R.y) + .02, R.z), 3.), g.damp*f*.75); c += skyCol*pow(1. - sat(dot(v, g.n)), 4.)*wet*.16*(1. - g.rough); frag = vec4(air(c*contact(wp), wp), 1.); }`;

export const farV = /* glsl */`out vec3 wp; out vec3 nr; void main(){ wp = position; nr = normal; gl_Position = projectionMatrix*viewMatrix*vec4(position, 1.); gl_Position.z = min(gl_Position.z, gl_Position.w*.99999); }`;
export const farF = /* glsl */`in vec3 wp; in vec3 nr; out vec4 frag; uniform vec3 farA, farB; void main(){ if(mirrored > .5 && wp.y < mirrorY) discard; vec3 n = normalize(nr*vec3(1.9, 1., 1.9)); vec2 wq = wp.xz + shift.xz; float a = N2(wq*.012), b = N(wq*.09), s = 1. - normalize(nr).y; vec3 c = mix(farA, farB, ss(.10, .32, s + .2*(a - .5)))*(.70 + .6*b)*(.8 + .4*a); float l = sat(dot(n, sunDir)); c *= skyCol*.72 + sunCol*solar*l*.62; frag = vec4(air(c, wp), 1.); }`;

export const skyF = /* glsl */`in vec2 uv0; out vec4 frag; uniform mat4 invVP; void main(){ vec4 q = invVP*vec4(uv0*2. - 1., 1., 1.); vec3 d = normalize(q.xyz/q.w - eye); if(mirrored > .5) d.y = abs(d.y); vec3 c = skyAt(d, 0.); float s = sat(dot(d, sunDir)); float low = 1. - ss(.0, .16, d.y); vec3 h = hazeFar + solar*sunCol*pow(s, 5.)*.22*(1. - .6*wet); c = mix(c, h, (1. - ss(.0, mix(.055, .17, sat(haze*150.)), d.y))*.94); c += solar*sunCol*(pow(s, 9.)*.10*(1. - .7*wet) + pow(s, 260.)*.55*(1. - .8*wet)); c = mix(c, hazeFar, mist); frag = vec4(c, 1.); }`;
export const fullV = /* glsl */`out vec2 uv0; void main(){ uv0 = position.xy*.5 + .5; gl_Position = vec4(position.xy, .99999, 1.); }`;

// ---------- plants ---------------------------------------------------------------------------------------------------
export const plantV = /* glsl */`
#ifdef LOW
uniform highp sampler2D heightT; uniform float cell, side; float Hs(vec2 p){ return textureLod(heightT, ((p + side)/cell + .5)/1025., 0.).r; }
#endif
in vec4 color; in vec4 iP; in vec4 iR; out vec3 wp; out vec3 nr; out vec2 tuv; out vec4 vc; out vec3 iv; out float up; uniform float windK; uniform vec3 carP;
void main(){ float a = iR.x*6.2832; mat2 R = mat2(cos(a), sin(a), -sin(a), cos(a)); vec3 p = position;
#ifdef BUSH
  { float k = fract(iR.x*7.31); vec3 s = k < .36 ? vec3(1.) : k < .70 ? vec3(1.42, .70, 1.16) : vec3(.70, 1.42, .78); p *= s; p.x += (k > .70 ? .26 : 0.)*p.y; float lump = sin(p.x*2.3 + iR.x*40.)*sin(p.z*2.7 + iR.y*31.)*sin(p.y*2.1 + 1.); p *= 1. + .20*lump; }   /* three shapes from one: round, low and wide, tall and leaning. No two have the same lumps */
#endif
  p.xz = R*p.xz; p *= iP.w; vec3 n = normal; n.xz = R*n.xz; up = p.y; if(iR.w > 0.){ p.xz += R*vec2(0., 1.)*iR.w*p.y; p.y *= 1. - .28*iR.w; }   /* plants on the bank lean over the road */
  vec2 wq = iP.xz + shift.xz, wt = wq - vec2(3.1, 1.3)*T; float gust = .15 + .85*pow(.5 + .5*(.5*sin(dot(wt, vec2(.047, .021))) + .3*sin(dot(wt, vec2(-.031, .079)) + 2.) + .2*sin(dot(wt, vec2(.113, -.067)) + 4.)), 2.);
  float sw = color.g*windK*gust; p.xz += normalize(vec2(3.1, 1.3))*sw*(.10*up*.4 + .05*sin(T*(2.1 - .06*min(up, 20.)) + wq.x*.7 + up*.35)*min(up, 6.)*.5); p += color.b*sw*.035*sin(T*vec3(7.3, 8.1, 6.7) + position.yzx*5.3 + wq.x);
  wp = iP.xyz + p;
#ifdef LOW
  wp.y += clamp(Hs(wp.xz) - Hs(iP.xz), -1.2, 1.2);   /* low plants follow the slope, or their flat bottoms hang in the air */
#endif
  if(up < 2.2){ vec2 d = wp.xz - carP.xz; float r = length(d); wp.xz += d/max(r, .1)*ss(1.9, .5, r)*.45*min(1., up); wp.y -= ss(1.6, .4, r)*.35*up; }
  nr = n; tuv = uv; vc = color; iv = iR.yzw; gl_Position = projectionMatrix*viewMatrix*vec4(wp, 1.); }`;
export const plantF = /* glsl */`
in vec3 wp; in vec3 nr; in vec2 tuv; in vec4 vc; in vec3 iv; in float up; out vec4 frag; uniform sampler2D leafT, barkT; uniform vec3 barkCol, leafTint, tB; uniform vec2 fade; uniform float rooted; uniform vec3 carP;
void main(){ if(mirrored > .5 && wp.y < mirrorY + .05) discard; float d = distance(wp, eye); float k = N(gl_FragCoord.xy*1.37 + 7.); if(mirrored < .5){ vec3 q = carP + vec3(0., .95, 0.) - eye; float s = dot(wp - eye, q)/dot(q, q); if(s < .86 && s > 0. && ss(1.25, .85, distance(wp, eye + q*s)/(.35 + 1.25*s)) > k) discard; }   /* nothing that grows may stand between you and the vehicle */ if(fade.y > 0. && ss(fade.x, fade.y, d) > k) discard; vec3 c; float leaf = step(.5, vc.b); vec3 n = normalize(nr); float sh = vc.r*1.275;
  if(leaf > .5){ vec4 t = texture(leafT, tuv, -.5); if(t.a < mix(.46, .30, ss(8., 50., d))) discard; c = t.rgb*leafTint*sh*(.80 + .42*iv.x);
#ifdef BUSH
  { float k = fract(iv.x*5.17 + iv.y*3.3); c *= k < .4 ? vec3(1.) : k < .72 ? vec3(1.20, 1.03, .74) : vec3(.70, .90, .80); }   /* fresh, olive, and a dark one */
#endif
 c = mix(c, c*vec3(1.22, 1.04, .62), ss(.62, 1., vc.a*.6 + iv.y*.5)*.55); c = mix(vec3(lum(c)), c, .78); if(rooted > .5){ float f = ss(.0, .26, up); c = mix(tB*.62, c, .25 + .75*f)*(.72 + .28*f); n = vec3(0., 1., 0.); } if(dot(n, eye - wp) < 0.) n = normalize(mix(-n, n, .55)); }
  else { vec3 t = texture(barkT, vec2(tuv.x*2., tuv.y*.55)).rgb/vec3(.258, .21, .166); c = barkCol*mix(vec3(1.), t, .75)*sh*(.8 + .3*iv.x); float m = ss(.45, .75, N((wp.xz + shift.xz)*2.3 + (wp.y + shift.y)*1.1))*wet; c = mix(c, c*vec3(.62, .84, .42), m*.55); }
  float b; vec3 l = light(c, wp, n, up*.8, 1., leaf, b); float f = pow(1. - abs(dot(normalize(eye - wp), n)), 3.); l += skyCol*f*wet*leaf*.055; frag = vec4(air(l, wp), 1.); }`;
export const cardV = /* glsl */`
in vec4 iP; in vec4 iR; out vec3 wp; out vec2 tuv; out vec3 iv; out float up, sz; uniform float slotSize[16]; uniform vec2 fadeIn;
void main(){ float k = iR.x; int s = int(k + .5); sz = slotSize[s]*iP.w; vec2 v = normalize(iP.xz - eye.xz); vec2 r = vec2(-v.y, v.x); float fl = iR.y > .5 ? 1. : -1.; wp = iP.xyz; wp.xz += r*position.x*sz*.5; up = (position.y*.5 + .5)*sz; wp.y += up - .15; wp.xz += normalize(vec2(3.1, 1.3))*.0022*up*up*.12*sin(T*1.3 + iP.x + shift.x);
  float fx = position.x*fl*.5 + .5; tuv = (vec2(float(s%4), float(s/4)) + vec2(.004 + .992*fx, .996 - .992*(position.y*.5 + .5)))/4.; iv = iR.yzw; gl_Position = projectionMatrix*viewMatrix*vec4(wp, 1.); }`;
export const cardF = /* glsl */`
in vec3 wp; in vec2 tuv; in vec3 iv; in float up, sz; out vec4 frag; uniform sampler2D cardT; uniform vec3 leafTint; uniform vec2 fadeIn;
void main(){ if(mirrored > .5 && wp.y < mirrorY + .05) discard; float d = distance(wp, eye); if(mirrored < .5 && ss(fadeIn.x, fadeIn.y, d) < N(gl_FragCoord.xy*1.37 + 7.)) discard; vec4 t = texture(cardT, tuv, -.6); if(t.a < mix(.44, .26, ss(40., 260., d))) discard;
  vec3 wq = wp + shift; float g1 = N(wq.xz*.9 + wq.y*.8), g2 = N(wq.xz*.25 + wq.y*.22); vec3 c = t.rgb*leafTint*(.82 + .36*iv.x)*(.80 + .24*g1 + .26*g2); c = mix(c, c*vec3(1.18, 1.03, .66), ss(.72, 1., iv.y)*.5); c = mix(vec3(lum(c)), c, .78); float h = up/sz; c *= mix(.62, 1.14, ss(.05, .85, h));
  vec3 n = normalize(vec3(eye.xz - wp.xz, 0.).xzy*vec3(1., 0., 1.)/max(d, 1.) + vec3(0., .55, 0.)); float b; vec3 l = light(c, wp, n, up*.8, 1., .8, b); frag = vec4(air(l, wp), 1.); }`;
// low plants for the ground shot from above, and blobs for the canopy map
export const blobV = /* glsl */`in vec4 iP; in vec4 iR; out vec2 q; out float k; uniform mat4 M; uniform float slotSize[16]; uniform float spread; void main(){ q = position.xy; float r = iR.x > 15.5 ? 1.0*iP.w : slotSize[int(iR.x + .5)]*iP.w*.30; k = iR.x > 15.5 ? .3 : 1.; float a = iR.y*6.28; vec3 w = iP.xyz + vec3(q.x*cos(a) - q.y*sin(a), 0., q.x*sin(a) + q.y*cos(a))*r*spread; w.y += slotSize[int(min(iR.x, 15.) + .5)]*iP.w*position.z; gl_Position = M*vec4(w, 1.); }`;
export const coverF = /* glsl */`in vec2 q; in float k; out vec4 frag; void main(){ float r = dot(q, q); if(r > 1.) discard; frag = vec4(vec3(.62*(1. - r*r)*k), 1.); }`;
export const dappleF = /* glsl */`in vec2 q; in float k; uniform sampler2D leafT; out vec4 frag; void main(){ vec2 t = (q*.5 + .5); float a = texture(leafT, (t + vec2(0., 0.))/4., -1.).a; float a2 = texture(leafT, (fract(t*1.9) + vec2(2., 0.))/4., -1.).a; if(max(a, a2*.9) < .5 || dot(q, q) > 1.) discard; frag = vec4(1.); }`;

// ---------- vehicles and props ---------------------------------------------------------------------------------------
export const solidV = /* glsl */`in vec4 color; in vec4 _mat; out vec3 wp, op, nr, on; out vec4 vc, mt; out vec2 tuv;
#ifdef INST
in vec4 iM0, iM1, iM2, iM3; in vec4 iC; out vec4 ic;
#endif
uniform float windK; uniform vec4 wag;
void main(){ op = position; on = normal; vc = color; mt = _mat; tuv = uv;
#ifdef INST
 mat4 M = mat4(iM0, iM1, iM2, iM3); ic = iC;
#else
 mat4 M = modelMatrix;
#endif
 vec3 p = position, nn = normal; if(_mat.a > .40 && _mat.a < .50){ float e = ss(.34, -.5, p.z); float f = wag.y - p.z*wag.z; p.x += wag.x*sin(f)*e + wag.w*(p.z*p.z*1.4 - .08); }   /* a fish swims: wag = how far, where in the stroke, waves along it, held bent */
 if(_mat.a > .32 && _mat.a < .35){ float u = uv.x, f = T*6.3 + M[3].x*.7 + M[3].z*.3; p.x += u*(.10*sin(f - u*6.5) + .05*sin(f*1.7 - u*11.))*windK; p.y -= u*u*.10*max(0., 1.4 - windK) - u*.03*sin(f*1.3 - u*5.); }   /* flags */
#ifdef INST
 if(iC.w > 0.){ float f = M[3].x*.31 + M[3].z*.17; p.y += iC.w*(.05*sin(T*1.1 + f) + .03*sin(T*1.9 + f*3.)) + p.z*.012*iC.w*sin(T*1.3 + f*2.) + p.x*.03*iC.w*sin(T*1.6 + f); }   /* moored boats ride the water */
	 bool man = _mat.a > .59 && _mat.a < .73; float who = M[3].x*1.3 + M[3].z*2.1; if(man){ float q = T*(3.4 + 1.4*fract(who*.37)) + who, b = ss(.2, 1.5, p.y); p += vec3(b*.016*sin(T*.9 + who), uv.x*sin(q), uv.y*sin(q + 1.2) + b*.012*sin(T*1.3 + who*1.7)); }   /* nobody stands quite still, and hands that work move */
	 if(iC.w < 0.){ float L = -2.*iC.w, s = mod(T*1.05 + who*3., 2.*L + 1.6), go = s < L ? s : s < L + .8 ? L : s < 2.*L + .8 ? 2.*L + .8 - s : 0., a = 3.14159*(clamp((s - L)/.8, 0., 1.) + clamp((s - 2.*L - .8)/.8, 0., 1.)), on_ = (s < L || (s > L + .8 && s < 2.*L + .8)) ? 1. : 0.; if(man && p.y < .8) p.z *= mix(.3, cos(T*6.4 + who), on_); p.y += on_*.022*abs(sin(T*6.4 + who)); mat2 R = mat2(cos(a), -sin(a), sin(a), cos(a)); p.xz = R*p.xz; nn.xz = R*nn.xz; p.z += (go - .5*L)/length(M[2].xyz); }   /* somebody who carries: there, turn, and back. iC.w = minus half the way in metres. What is on their head walks with them */
#endif
 wp = (M*vec4(p, 1.)).xyz; nr = normalize(mat3(M)*nn); gl_Position = projectionMatrix*viewMatrix*vec4(wp, 1.); }`;
/** Boats and the people in them. mat.a: .04 thatch, .16 planks, .12 tar, .34 flag, .36 net. A wet, green band at the waterline, salt above it. */
export const boatF = /* glsl */`
in vec3 wp, op, nr, on; in vec4 vc, mt; in vec2 tuv; out vec4 frag; uniform float grime, lampOn; uniform vec3 mudCol, tA; uniform sampler2D thatchT, barkT; uniform float keyed; uniform vec4 lampP;
#ifdef WORDS
uniform sampler2D wordsT; uniform vec3 inkC;
#endif
vec3 tri(sampler2D t, vec3 p, vec3 w){ return texture(t, p.zy).rgb*w.x + texture(t, p.xz).rgb*w.y + texture(t, p.xy).rgb*w.z; }
void main(){ if(mirrored > .5 && wp.y < mirrorY - .05) discard; vec3 n = normalize(nr), v = normalize(eye - wp); if(dot(n, v) < 0.) n = -n; float d = distance(wp, eye); vec3 c = vc.rgb;
#ifdef WORDS
  if(texture(wordsT, 1. - tuv).a < .45) discard; c = inkC;
#endif
  float ro = mt.r, me = mt.g, coat = mt.b, g = mt.a; vec3 lp = (carInv*vec4(wp, 1.)).xyz; float h = lp.y; bool cloth = ro > .9 || (g > .30 && g < .40);
  vec3 w = pow(abs(on), vec3(4.)); w /= w.x + w.y + w.z; float a = N2(lp.xz*2.3 + lp.y*3.), b = N(lp.xz*9. + lp.y*13.), f = N(lp.zy*31. + lp.x*17.);
  if(g > .02 && g < .06) c *= mix(vec3(1.), tri(thatchT, op*.9, w)/vec3(.33, .313, .286), .9);
  else if(g > .10 && g < .20){ vec3 t = tri(barkT, op.yxz*vec3(1.6, 1.6, .22), w.yxz)/vec3(.258, .21, .166); c *= mix(vec3(1.), t, g < .14 ? .35 : .75); c *= .86 + .28*N(vec2(lp.z*.6, lp.x*21. + lp.y*27.)); }
  else if(g > .35 && g < .40){ vec2 u = lp.xz*46. + lp.y*31.; float m = max(abs(fract(u.x + u.y) - .5), abs(fract(u.x - u.y) - .5)); c *= .62 + .75*ss(.36, .48, m) + .3*(b - .5); }
  else if(g > .40 && g < .50){ float body = step(.8, coat), shine = N(op.zy*vec2(70., 90.)); vec2 s = vec2(tuv.x*92., acos(clamp(tuv.y, -1., 1.))*15.); s.y += .5*mod(floor(s.x), 2.); vec2 sq = fract(s) - vec2(.38, .5); float sc = length(sq*vec2(.85, 1.)), in_ = body*ss(.24, .30, tuv.x)*ss(9., 3., d); c *= 1. - .34*ss(.34, .60, sc)*in_; c *= 1. + .30*(N(floor(s)*7.7) - .5)*in_; n = normalize(n + in_*.16*vec3(0., sq.y, sq.x)); if(body < .5) c *= .86 + .22*abs(sin(tuv.x*60.)); c *= .92 + .16*shine; c = mix(c, c*vec3(1.08, 1.0, 1.10) + vec3(.02, .03, .05), .35*ss(.1, .7, abs(on.x))); coat = 1.; }
  else if(!cloth) { float chip = ss(.66, .74, a*.55 + f*.45); c = mix(c, vec3(.36, .28, .20), chip*.55*grime*(1. - me)); c *= .90 + .18*b; } else c *= .94 + .08*a;
  if(!cloth && g < .30){ float wetb = ss(.34, .10, h + .10*(a - .5)); vec3 weed = mix(vec3(.16, .20, .09), vec3(.10, .12, .10), b); float outer = ss(-.02, .06, hullD(lp) + .10); c = mix(c, weed, ss(.16, .02, h + .12*(b - .5))*.7*outer*grime); c *= 1. - .30*wetb*outer; ro = mix(ro, .18, wetb*.8*outer); coat = max(coat, wetb*outer*.7); float salt = bell((h - .40 - .16*a)/.07)*outer*grime*(1. - wet); c = mix(c, vec3(.74, .74, .70), salt*.22*f); }
  vec2 dc = lp.xy*34. + lp.z*21.; vec4 r4 = textureLod(noiseT, (floor(dc) + .5)/256., 0.); vec2 dp = fract(dc) - .5 - (r4.xy - .5)*.5; float bead = wet*(1. - ss(.10, .16 + .12*r4.w, length(dp)))*step(.62, r4.z)*(cloth ? 0. : 1.)*ss(9., 4., d); n = normalize(n + vec3(dp, 0.)*bead*3.); c *= mix(1., .80, wet*sat(n.y)*(cloth ? .7 : 1.)); ro = mix(ro, .22, wet*sat(n.y)*.7*(cloth ? .2 : 1.));
  float ao = vc.a; float k; vec3 l = light(c, wp, n, max(0., h)*.25, mix(ao, 1., .14), g > .30 && g < .35 ? .8 : 0., k); vec3 R = reflect(-v, n); vec3 env = skyAt(vec3(R.x, abs(R.y) + .02, R.z), 1. + ro*6.5); env = mix(env, hazeFar*vec3(.55, .62, .66), ss(.05, -.15, R.y)*.8);
  float nv = sat(dot(n, v)), fr = pow(1. - nv, 5.); float F = mix(.03, .70, me) + (1. - me)*coat*(.03 + .55*fr) + (1. - me)*.10*fr*(1. - ro); l = mix(l, l*.35, me*.9); l += env*F*mix(vec3(1.), c*1.35 + .12, me)*(.25 + .75*ao)*(cloth ? .4 : 1.);
  vec3 H = normalize(v + sunDir); float gl = mix(420., 9., sqrt(ro)); l += sunCol*k*pow(sat(dot(n, H)), gl)*(gl + 8.)/70.*(.05 + .7*coat + me*.7)*(cloth ? .1 : 1.)*sat(dot(n, sunDir)*4.)*ao;
  /* the lamp on your boat: warm on everything near it, and bright itself. Low by day, strong in the rain */
  float lit = lampP.w*mix(.22, 1., lampOn); if(lit > 0.){ vec3 q = lampP.xyz - lp; float r2 = dot(q, q); l += c*vec3(1.5, .88, .38)*lit*(.35 + .65*sat(dot(normalize(mat3(carInv)*n), normalize(q)) + .3))/(.35 + 1.6*r2); if(g > .20 && g < .30 && r2 < .06) l = mix(l, vec3(2.3, 1.55, .75), lit); }
  frag = vec4(mix(l, air(l, wp), .8), keyed); }`;
export const propF = /* glsl */`
in vec3 wp, op, nr, on; in vec4 vc, mt; in vec2 tuv; in vec4 ic; out vec4 frag; uniform sampler2D thatchT, plasterT, barkT, gC, signT; uniform vec3 mC;
vec3 tri(sampler2D t, vec3 p, vec3 w){ return texture(t, p.zy).rgb*w.x + texture(t, p.xz).rgb*w.y + texture(t, p.xy).rgb*w.z; }
/* what a person wears comes from the person: ic is the colour of the shirt, and the rest is worked out from it */
vec3 worn(vec3 c, float g, vec3 d){ if(g > .325 && g < .335) return c; if(g < .55 || g > .76) return c*d; if(g < .62) return d; if(g < .66){ vec3 q = d.brg; return mix(vec3(dot(q, vec3(.3, .5, .2))), q, .42)*.62 + vec3(.05, .045, .04); } if(g < .70) return mix(d.gbr, vec3(.86, .76, .58), .62); return c*(.74 + .55*fract(d.r*7.3 + d.g*3.1)); }
void main(){ if(mirrored > .5 && wp.y < mirrorY + .02) discard; vec3 n = normalize(nr), v = normalize(eye - wp); float d2 = distance(wp, eye); if(dot(n, v) < 0.) n = -n; float g = mt.a; vec3 c = worn(vc.rgb, g, ic.rgb);
#ifdef SIGN
  c = texture(signT, tuv).rgb;
#endif
  vec3 w = pow(abs(on), vec3(4.)); w /= w.x + w.y + w.z; vec3 wq = wp + shift; float a = N2(wq.xz*1.3 + wq.y*1.7), b = N(wq.xz*9. + wq.y*11.);
  if(g > .02 && g < .06) c *= mix(vec3(1.), tri(thatchT, op*.42, w)/vec3(.33, .313, .286), .9); else if(g < .10 && g > .06) c *= mix(vec3(1.), tri(plasterT, op*.55, w)/vec3(.448, .353, .235), .55); else if(g > .10 && g < .14) c *= mix(vec3(1.), tri(gC, op*.30, w)/mC, .95); else if(g > .14 && g < .2) c *= mix(vec3(1.), tri(barkT, op*vec3(1.1, .35, 1.1), w)/vec3(.258, .21, .166), .6);
  float foot = ss(.55, .0, op.y + .35*(a - .5)); c = mix(c, c*vec3(.66, .60, .50), foot*.6); c *= .84 + .3*a; float moss = ss(.55, .9, n.y*.6 + a*.6)*wet*step(.05, g); c = mix(c, c*vec3(.6, .86, .42), moss*.6); c *= mix(1., .80, wet*n.y*.8);
  float k; if(g > .35 && g < .40){ vec2 u = op.xz*4.4 + op.y*2.; float m = max(abs(fract(u.x + u.y) - .5), abs(fract(u.x - u.y) - .5)); if(d2 < 60. && m < .40 && b > .25) discard; } vec3 l = light(c, wp, n, max(0., op.y - 1.)*.3, vc.a, g > .30 && g < .35 ? .8 : 0., k); vec3 R = reflect(-v, n); float f = pow(1. - sat(dot(n, v)), 4.); l += skyAt(vec3(R.x, abs(R.y), R.z), 5.)*(f*(.10 + .30*wet)*(1. - mt.r*.7) + mt.g*.22)*mix(1., .5, cover(wp, 0.)); frag = vec4(air(l, wp), 1.); }`;
export const rainV = /* glsl */`out vec2 q; out float al; uniform mat4 VP, prevVP; uniform vec3 camV; void main(){ int i = gl_InstanceID; vec4 h = texelFetch(noiseT, ivec2(i%256, i/256), 0), j = texelFetch(noiseT, ivec2(i%256, i/256 + 97), 0); vec3 box = vec3(26., 14., 26.); vec3 vel = vec3(2.4 + 1.4*j.x, -8.6 - 2.4*j.y, 1.0); vec3 p = mod(h.xyz*box + vel*T - (eye + shift) + box*.5, box) - box*.5 + eye; vec3 b = p - (vel - camV)*.024; vec4 a0 = VP*vec4(p, 1.), a1 = VP*vec4(b, 1.); q = position.xy; float r = length(p - eye); al = (.14 + .44*j.z*j.z)*ss(1.0, 2.6, r)*ss(13., 7., r)*wet; if(a0.w < .3 || a1.w < .3){ gl_Position = vec4(3.); return; } vec2 s0 = a0.xy/a0.w, s1 = a1.xy/a1.w; vec2 d = (s1 - s0)*res; vec2 t = normalize(d + 1e-4), nn = vec2(-t.y, t.x); float w = max(.7, res.y*.0021/a0.w); vec2 c = mix(s0, s1, q.y*.5 + .5); c += nn*q.x*w*2./res; gl_Position = vec4(c, a0.z/a0.w, 1.); }`;
export const rainF = /* glsl */`in vec2 q; in float al; out vec4 frag; void main(){ frag = vec4(skyCol*vec3(.86, .92, .97), al*(1. - q.x*q.x)*ss(-1., -.2, q.y)*ss(1., .3, q.y)); }`;
export const puffV = /* glsl */`in vec4 pA, pB, pC; out vec2 q; out vec4 m; out vec3 wp; uniform mat4 VP, prevVP; uniform float shutter, expo; void main(){ q = position.xy; m = pC; vec4 a = VP*vec4(pA.xyz, 1.); wp = pA.xyz; if(pB.w < .002 || a.w < .25){ gl_Position = vec4(3.); return; } vec4 b = VP*vec4(pA.xyz - pB.xyz*(pC.x < .5 ? .02 : .0), 1.), b0 = prevVP*vec4(pA.xyz, 1.); vec2 d = (a.xy/a.w - b.xy/b.w)*res*.5; if(pC.x < .5 && b0.w > .25) d += clamp((a.xy/a.w - b0.xy/b0.w)*expo*shutter, -.05, .05)*res*.5; float L = length(d); vec2 t = L > .5 ? d/L : vec2(0., 1.), n = vec2(-t.y, t.x); float r = pA.w*res.y/a.w; gl_Position = vec4(a.xy/a.w + (n*q.x*r + t*q.y*(r + L*.5))*2./res, a.z/a.w, 1.); m.w = pB.w; }`;
export const puffF = /* glsl */`in vec2 q; in vec4 m; in vec3 wp; out vec4 frag; uniform sampler2D depthT; uniform vec3 dustCol; uniform vec2 nf; void main(){ float r = dot(q, q); if(r > 1.) discard; float z = texture(depthT, gl_FragCoord.xy/res).r; float lz = nf.x*nf.y/(nf.y - z*(nf.y - nf.x)), pz = nf.x*nf.y/(nf.y - gl_FragCoord.z*(nf.y - nf.x)); if(pz > lz + .02) discard; if(m.x < .5){ vec3 c = skyCol*(.70 + .45*ss(-.2, .8, q.y + q.x*.4)); frag = vec4(c + sunCol*beam(wp)*.25, m.w*(1. - r)*.95); } else { vec2 u = q*1.7 + m.yz*9.; float f = N(u*2. + T*.2)*.55 + N(u*5.)*.3 + N(u*11.)*.15; vec3 c = mix(skyCol*.82, dustCol*(skyCol*.95 + sunCol*beam(wp)*.85), dustiness); frag = vec4(air(c, wp), m.w*pow(1. - r, 1.5)*(.2 + 1.5*f)*sat((lz - pz)*1.6)); } }`;

// ---------- the camera -----------------------------------------------------------------------------------------------
export const shutterF = /* glsl */`
in vec2 uv0; out vec4 frag; uniform sampler2D sceneT, depthT; uniform mat4 invVP, prevVP; uniform vec2 nf; uniform float shutter, expo, dof, focus; uniform int taps;
float lin(float z){ return nf.x*nf.y/(nf.y - z*(nf.y - nf.x)); }
void main(){ vec4 a = texture(sceneT, uv0); float z = texture(depthT, uv0).r; float own = step(a.a, .75); vec4 w = invVP*vec4(uv0*2. - 1., z*2. - 1., 1.); w /= w.w; vec4 p = prevVP*w; vec2 mv = clamp((p.xy/p.w*.5 + .5 - uv0)*shutter*expo*mix(.62, 1.15, ss(.10, .46, abs(uv0.x - .5))), vec2(-.075), vec2(.075))*(1. - own); float d = lin(z); float px = res.y/1080.;
  float far = ss(focus + 5., focus + 75., d)*5.5, near = ss(focus*.62, focus*.18, d)*11.; float coc = (far + near)*px*dof*(1. - own); float j = N(gl_FragCoord.xy*1.7 + fract(T*7.)*83.); vec3 sum = a.rgb; float ws = 1.; float n = float(taps);
  if(dot(mv*res, mv*res) > .25 || coc > .4) for(int i = 0; i < taps; i++){ float f = (float(i) + j)/n; float an = 2.39996*float(i) + 6.283*j; vec2 o = mv*(f - .5) + vec2(cos(an), sin(an))*sqrt(f)*coc/res; vec4 s = textureLod(sceneT, uv0 + o, 0.); float sd = lin(textureLod(depthT, uv0 + o, 0.).r); float k = step(.75, s.a)*(sd < d - 2.5 && coc < 1.5 ? .35 : 1.); k *= 1. + 1.2*ss(.8, 1., lum(s.rgb))*sat(coc*.3); sum += s.rgb*k; ws += k; }
  vec3 c = sum/ws; vec3 ray = w.xyz - eye; float L = min(length(ray), 70.); ray = normalize(ray); float sa = sat(dot(ray, sunDir));
  if(solar > .02){ float g = 0.; for(int i = 0; i < 7; i++){ float t = (float(i) + j)/7.; t = t*t; vec3 q = eye + ray*L*t; vec3 m = (sunM*vec4(q, 1.)).xyz*.5 + .5; g += texture(sunT, m)*ss(.5, .42, max(abs(m.x - .5), abs(m.y - .5))); } g /= 7.; c += sunCol*solar*g*(1. - exp(-L*.03))*(.045 + .24*pow(sa, 4.) + .30*pow(sa, 20.))*(1. - .75*own)*sat(haze*90.); }
  if(z < .99999 && d < 40.){ vec3 nn = normalize(cross(dFdx(w.xyz), dFdy(w.xyz))); if(dot(nn, w.xyz - eye) > 0.) nn = -nn; float oc = 0.; for(int i = 0; i < 6; i++){ float an = 1.047*float(i) + 6.283*j; vec2 o = vec2(cos(an), sin(an)*res.x/res.y)*clamp(.34/d, .003, .05)*(.3 + .7*fract(j + float(i)*.618)); float zz = texture(depthT, uv0 + o).r; vec4 q = invVP*vec4((uv0 + o)*2. - 1., zz*2. - 1., 1.); vec3 e = q.xyz/q.w - w.xyz; float l = length(e); oc += max(0., dot(e, nn)/max(l, .001) - .12)*ss(1.1, .15, l); } c *= 1. - min(.46, oc*.17)*ss(40., 22., d); }
  frag = vec4(c, 1.); }`;
export const postF = /* glsl */`
in vec2 uv0; out vec4 frag; uniform sampler2D lensT; uniform float splash, warmth, dropsOn;
void main(){ vec2 rel = uv0 - .5; vec2 p = rel*vec2(res.x/res.y, 1.); float rr = dot(p, p); vec2 st = .5 + rel*(.988 + .016*rr); vec2 bend = vec2(0.); float bead = 0., lit = 0.;
  if(wet > .02 && dropsOn > 0.) for(int k = 0; k < 2; k++){ float fr = k == 0 ? 7. : 15.; vec2 g = p*fr + float(k)*13.7; vec2 id = floor(g); vec4 h = textureLod(noiseT, (id + .5)/256., 0.); float cyc = T*(.10 + .12*h.x) + h.w; vec4 h2 = textureLod(noiseT, (id + floor(cyc)*vec2(17., 41.) + .5)/256., 0.); float ph = fract(cyc); vec2 q = fract(g) - .5 - (h2.xy - .5)*.55; q.y += .20*ph*ph*h2.w; float rad = (.03 + .15*h2.w*h2.w*h2.w); vec2 u = q/rad; u.y *= .86; float r = length(u); float on = step(1. - (.045 + .16*splash)*wet*(.35 + 1.5*ss(.1, .8, rr)), h2.z)*ss(0., .06, ph)*ss(1., .75, ph); float m = on*(1. - ss(.72, 1.08, r)); bend += u*m*vec2(.05, .085); bead = max(bead, m); lit += m*(bell(length(u - vec2(-.25, .45))/.34)*.45 - .22*ss(.2, .95, -u.y)); }
  vec3 a = textureLod(lensT, st + bend, bead*2.4).rgb; vec2 ca = rel*rr*.0016; a.r = mix(textureLod(lensT, st + ca, 0.).r, a.r, bead); a.b = mix(textureLod(lensT, st - ca, 0.).b, a.b, bead); a += lit*skyCol;
  vec3 soft = textureLod(lensT, st, 1.4).rgb; a += clamp((a - soft)*.24, -.05, .045)*(1. - bead); vec3 wide = textureLod(lensT, st, 4.).rgb, halo = textureLod(lensT, st, 6.).rgb; a += max(wide - .66, 0.)*.24 + max(halo - .56, 0.)*.22; a = mix(a, wide, .10*ss(.25, 1., rr)); a += (a - wide)*.055;
  vec3 met = textureLod(lensT, vec2(.5, .46), 9.).rgb; a *= clamp(1.14 - .42*(lum(met) - .36), .95, 1.20)*(1. - .46*rr*.62);
  float k = lum(a); float hot = ss(.12, .4, a.r - a.b)*ss(.08, .34, a.r - a.g); float green = ss(.01, .10, a.g - a.r)*ss(.01, .10, a.g - a.b); a = mix(a, a*vec3(.90, .955, 1.08), green*mix(1., .35, warmth)); a = mix(vec3(lum(a)), a, mix(.86, .93, warmth) + .13*hot);
  a *= mix(mix(vec3(.82, .97, 1.06), vec3(.985, 1.0, .998), warmth), mix(vec3(.985, 1.0, 1.012), vec3(1.058, 1.004, .925), warmth), ss(.10, .62, k)); a = max(vec3(0.), (a - .24)*mix(1.20, 1.12, warmth) + .215); a = mix(a, a*a*(3. - 2.*a), .13); a = min(a, .68) + .335*(1. - exp(-max(a - .68, 0.)*3.)); a += vec3(.008, .012, .015)*(1. - ss(0., .25, k));
  a += (textureLod(noiseT, (mod(floor(gl_FragCoord.xy) + floor(T*60.)*vec2(19., 7.), 256.) + .5)/256., 0.).g - .5)*.020*(1. - .5*k); frag = vec4(a, 1.); }`;
