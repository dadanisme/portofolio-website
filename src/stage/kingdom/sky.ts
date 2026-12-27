import { HEAD } from "../shaders/common";
import { AIR } from "./shaders";

export const SKY_VERT = `${HEAD}
out vec2 v_ndc;
void main() {
  v_ndc = vec2(gl_VertexID == 1 ? 3.0 : -1.0, gl_VertexID == 2 ? 3.0 : -1.0);
  gl_Position = vec4(v_ndc, 0.0, 1.0);
}
`;

export const SKY_FRAG = `${HEAD}
${AIR}
in vec2 v_ndc;
uniform vec3 u_eye, u_right, u_up, u_fwd;
uniform vec4 u_lens;
uniform float u_horizon, u_level, u_voxel, u_half, u_time, u_far;
uniform sampler2D u_coast;
out vec4 color;

float hash(vec2 p) {
  vec3 q = fract(vec3(p.xyx) * 0.1031);
  q += dot(q, q.yzx + 33.33);
  return fract((q.x + q.y) * q.z);
}
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f = f * f * (3.0 - 2.0 * f);
  return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + 1.0), f.x), f.y);
}

vec3 sky(vec3 dir) {
  float g = clamp((v_ndc.y - u_horizon) / max(1.0 - u_horizon, 0.55), 0.0, 1.0);
  vec3 rose = mix(vec3(0.42, 0.24, 0.43), vec3(0.90, 0.62, 0.66), u_dawn);
  vec3 deep = mix(vec3(0.07, 0.09, 0.22), vec3(0.30, 0.42, 0.68), u_dawn);
  vec3 c = mix(horizonColour(dir), rose, smoothstep(0.0, 0.42, g));
  return mix(c, deep, smoothstep(0.3, 1.0, g));
}

vec3 glow(vec3 dir) {
  vec2 flatSun = normalize(u_sun.xz);
  float side = dot(flatSun, normalize(u_right.xz));
  float ahead = dot(flatSun, normalize(u_fwd.xz));
  float at = ahead > 0.3 ? clamp(side / ahead * 1.6, -1.05, 1.05) : (side < 0.0 ? -1.05 : 1.05);
  vec2 d = vec2((v_ndc.x - at) * 0.8, (v_ndc.y - u_horizon - 0.04 - 0.12 * u_dawn) * 1.7);
  float low = dir.y < 0.0 ? exp(dir.y * 14.0) : 1.0;
  return mix(vec3(0.22, 0.07, 0.06), vec3(0.34, 0.22, 0.08), u_dawn) * exp(-dot(d, d) * 2.6) * low;
}

vec3 sea(vec3 dir) {
  float t = (u_level - u_eye.y) / min(dir.y, -0.0005);
  vec3 p = u_eye + dir * t;
  vec2 uv = p.xz / (2.0 * u_half) + 0.5;
  vec2 coast = texture(u_coast, uv).rg;
  float inMap = step(abs(uv.x - 0.5), 0.499) * step(abs(uv.y - 0.5), 0.499);
  float shore = mix(64.0, coast.r * 64.0, inMap);
  float near = smoothstep(46.0, 0.0, shore);
  float wave = noise(p.xz * vec2(0.045, 0.085) + vec2(u_time * 0.12, u_time * 0.21));
  vec3 deep = mix(vec3(0.055, 0.11, 0.22), vec3(0.10, 0.31, 0.45), u_dawn);
  vec3 shallow = mix(vec3(0.09, 0.24, 0.32), vec3(0.24, 0.60, 0.60), u_dawn);
  vec3 c = mix(deep, shallow, near * near);
  c *= 0.94 + 0.12 * wave;
  c *= 1.0 - 0.34 * coast.g * inMap;
  float graze = pow(1.0 - clamp(-dir.y, 0.0, 1.0), 5.0);
  c = mix(c, horizonColour(dir), graze * (0.5 + 0.22 * wave));
  float foam = smoothstep(u_voxel * 1.7, 0.0, shore + (wave - 0.5) * 5.0 + sin(u_time * 0.9 + wave * 9.0));
  c = mix(c, mix(vec3(0.45, 0.45, 0.58), vec3(0.95, 0.90, 0.84), u_dawn), foam * 0.65 * inMap);
  vec2 cell = floor((p.xz + vec2(u_time * 1.3, 0.0)) / vec2(6.0, 2.4));
  float h = hash(cell);
  float path = pow(max(dot(normalize(dir.xz), normalize(u_sun.xz)) * 0.5 + 0.5, 0.0), 2.0);
  float blink = max(sin(u_time * 1.1 + h * 190.0), 0.0);
  float glint = step(0.983 - 0.022 * path, h) * blink * (1.0 - coast.g * inMap);
  float fade = clamp(1.6 - t / (u_far * 1.3), 0.0, 1.0);
  c += mix(vec3(0.55, 0.30, 0.36), vec3(1.0, 0.82, 0.55), u_dawn) * glint * fade * (0.2 + 0.36 * path);
  float mist = 1.0 - exp(-max(t - u_far * 0.9, 0.0) / (u_far * 2.6));
  c = mix(c, horizonColour(dir), mist * 0.75);
  return mix(c, horizonColour(dir), smoothstep(-0.035, 0.0, dir.y));
}

void main() {
  vec2 s = (v_ndc - u_lens.zw) * u_lens.xy;
  vec3 dir = normalize(u_fwd + u_right * s.x + u_up * s.y);
  vec3 c = (dir.y < 0.0 ? sea(dir) : sky(dir)) + glow(dir);
  c += (hash(gl_FragCoord.xy) - 0.5) / 255.0;
  color = vec4(c, 1.0);
}
`;
