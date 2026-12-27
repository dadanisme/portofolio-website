import { CAMERA, HEAD, LIGHT, QUAD } from "./common";

const PLACE = `
uniform vec4 u_uv;
uniform vec4 u_box;
uniform mat3 u_model;
uniform vec4 u_pose;
uniform vec2 u_lean;
out vec2 v_uv;
out vec3 v_world;
vec3 place() {
  vec2 local = u_box.xy + a_pos * u_box.zw;
  vec2 w = (u_model * vec3(local, 1.0)).xy;
  float dx = w.x - u_pose.w;
  float z = u_pose.x + dx * u_pose.z + (u_lean.x - w.y) * u_lean.y;
  v_uv = u_uv.xy + a_pos * u_uv.zw;
  return vec3(u_pose.w + dx * u_pose.y, w.y, z);
}
`;

/** Projects leather from the lamp onto the cloth, in cloth space. */
export const shadowVert = `${HEAD}${QUAD}
uniform vec3 u_lamp;
uniform vec2 u_half;
${PLACE}
void main() {
  vec3 p = place();
  v_world = p;
  float w = max(u_lamp.z - p.z, u_lamp.z * 0.12) / u_lamp.z;
  vec2 s = u_lamp.xy * w + p.xy - u_lamp.xy;
  gl_Position = vec4(s.x / u_half.x, -s.y / u_half.y, 0.0, w);
}`;

export const shadowFrag = `${HEAD}
in vec2 v_uv;
in vec3 v_world;
uniform sampler2D u_mask;
uniform sampler2D u_paint;
uniform vec4 u_soft;
uniform vec4 u_tint;
uniform float u_stain;
out vec4 o;
void main() {
  float z = max(v_world.z, 0.0);
  float blur = u_soft.y * z / max(u_soft.z - z, 1.0) + u_soft.w;
  float texels = blur * u_soft.x;
  float lod = max(log2(max(texels, 0.001)), 0.0);
  vec2 r = texels * 0.75 / vec2(textureSize(u_mask, 0));
  float a = textureLod(u_mask, v_uv, lod).r * 0.28;
  a += textureLod(u_mask, v_uv + r * vec2(0.92, 0.38), lod).r * 0.18;
  a += textureLod(u_mask, v_uv + r * vec2(-0.38, 0.92), lod).r * 0.18;
  a += textureLod(u_mask, v_uv + r * vec2(-0.92, -0.38), lod).r * 0.18;
  a += textureLod(u_mask, v_uv + r * vec2(0.38, -0.92), lod).r * 0.18;
  vec3 through = u_tint.rgb;
  if (u_stain > 0.0) {
    vec3 paint = textureLod(u_paint, v_uv, lod).rgb;
    through = mix(through, paint * paint * 0.34, u_stain);
  }
  vec3 fringe = vec3(pow(a, 1.35), a, pow(a, 0.8));
  o = vec4(mix(vec3(1.0), through, fringe * u_tint.w), 1.0);
}`;

export const paintVert = `${HEAD}${QUAD}${CAMERA}${PLACE}
void main() {
  vec3 p = place();
  v_world = p;
  gl_Position = project(p);
}`;

export const paintFrag = `${HEAD}${LIGHT}
in vec2 v_uv;
in vec3 v_world;
uniform sampler2D u_mask;
uniform sampler2D u_paint;
uniform vec2 u_look;
out vec4 o;
void main() {
  float a = texture(u_mask, v_uv).r;
  if (a < 0.004) discard;
  vec3 c = texture(u_paint, v_uv).rgb;
  float e = clamp(lampAt(vec3(v_world.xy, 0.0)), 0.0, 1.6);
  vec3 warm = mix(vec3(0.42, 0.2, 0.13), vec3(1.1, 0.98, 0.84), smoothstep(0.05, 0.95, e));
  c = c * c * warm * u_look.y;
  o = vec4(sqrt(c), 1.0) * a * u_look.x;
}`;
