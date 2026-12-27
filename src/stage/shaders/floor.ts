import { CAMERA, HEAD, QUAD } from "./common";

export const floorVert = `${HEAD}${QUAD}${CAMERA}
uniform vec4 u_area;
uniform float u_level;
out vec2 v_p;
void main() {
  v_p = u_area.xy + a_pos * u_area.zw;
  gl_Position = project(vec3(v_p.x, u_level, v_p.y));
}`;

/** A woven mat over dark boards, lit by the lamp and by the glowing cloth. */
export const floorFrag = `${HEAD}
in vec2 v_p;
uniform sampler2D u_noise;
uniform vec3 u_lamp;
uniform vec4 u_area;
uniform float u_power;
uniform float u_level;
uniform float u_step;
out vec4 o;
void main() {
  vec2 d = v_p - vec2(u_lamp.x, u_lamp.z);
  float h = (u_level - u_lamp.y) * 1.25;
  float e = u_power * pow(h * h / (h * h + dot(d, d)), 1.25);
  float through = smoothstep(u_lamp.z * 0.02, -u_lamp.z * 0.02, v_p.y);
  e *= mix(1.0, 0.3, through);
  vec2 cell = v_p / u_step;
  float turn = mod(floor(cell.x) + floor(cell.y), 2.0);
  vec2 f = fract(cell);
  float strand = mix(f.x, f.y, turn);
  float round = 0.72 + 0.28 * sin(strand * 3.14159);
  float grain = texture(u_noise, v_p * vec2(0.0021, 0.0011)).g;
  float fine = clamp(1.0 - fwidth(cell.y) * 1.6, 0.0, 1.0);
  vec3 mat = mix(vec3(0.3, 0.15, 0.07), vec3(0.4, 0.2, 0.085), turn * 0.6 + grain * 0.4);
  mat *= mix(0.86, round, fine);
  vec2 rim = min(v_p - u_area.xy, u_area.xy + u_area.zw - v_p) / u_lamp.z;
  float fade = smoothstep(0.0, 0.9, min(rim.x, rim.y));
  vec3 lit = mat * vec3(1.15, 0.72, 0.42) * e * 1.5 * fade;
  o = vec4(vec3(0.078, 0.031, 0.02) + lit, 1.0);
}`;
