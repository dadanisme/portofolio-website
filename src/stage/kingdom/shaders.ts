import { HEAD } from "../shaders/common";

/** Direction toward the low sun, the same one the shadows were baked with. */
export const SUN = [-0.74, 0.5, 0.45] as const;

export const AIR = `
uniform float u_dawn;
uniform vec3 u_sun;
vec3 horizonColour(vec3 dir) {
  float toward = max(dot(normalize(dir.xz), normalize(u_sun.xz)), 0.0);
  vec3 cold = mix(vec3(0.50, 0.37, 0.52), vec3(0.72, 0.44, 0.46), toward);
  vec3 warm = mix(vec3(0.95, 0.80, 0.74), vec3(1.0, 0.84, 0.62), toward);
  return mix(cold, warm, u_dawn);
}
`;

export const VOXEL_VERT = `${HEAD}
${AIR}
in ivec3 a_cell;
in uvec4 a_quad;
in uint a_ao;
uniform mat4 u_clip;
uniform vec3 u_eye, u_origin;
uniform float u_voxel, u_level, u_far;
uniform sampler2D u_palette;
out vec3 v_colour;
out vec3 v_block;
out vec4 v_haze;

void main() {
  int face = int(a_quad.w) & 7;
  float shadow = float((int(a_quad.w) >> 3) & 1);
  int axis = face / 2;
  float facing = (face & 1) == 0 ? 1.0 : -1.0;
  vec3 n = vec3(0.0);
  n[axis] = facing;
  vec3 du = axis == 0 ? vec3(0, 0, 1) : vec3(1, 0, 0);
  vec3 dv = axis == 1 ? vec3(0, 0, 1) : vec3(0, 1, 0);

  int ao[4] = int[4](int(a_ao) & 3, (int(a_ao) >> 2) & 3, (int(a_ao) >> 4) & 3, (int(a_ao) >> 6) & 3);
  bool flip = ao[0] + ao[2] < ao[1] + ao[3];
  ivec2 corner = ivec2(gl_VertexID & 1, gl_VertexID >> 1);
  if (flip) corner = ivec2(1 - corner.y, corner.x);
  int which = corner.y == 0 ? corner.x : 3 - corner.x;

  vec2 size = vec2(a_quad.xy);
  vec2 at = vec2(corner) * size + (vec2(corner) - 0.5) * 0.012;
  vec3 cell = vec3(a_cell) + max(n, 0.0) + du * at.x + dv * at.y;
  vec3 p = u_origin + cell * u_voxel;
  p.y = max(p.y, u_level);
  if (dot(n, u_eye - p) <= 0.0) {
    gl_Position = vec4(2.0, 2.0, 2.0, 1.0);
    return;
  }
  gl_Position = u_clip * vec4(p, 1.0);

  vec4 paint = texelFetch(u_palette, ivec2(int(a_quad.z), 0), 0);
  int flags = int(paint.a * 255.0 + 0.5);
  float sunlit = max(dot(n, u_sun), 0.0) * (1.0 - shadow);
  vec3 sunColour = mix(vec3(0.50, 0.20, 0.16), vec3(1.14, 0.85, 0.55), u_dawn);
  vec3 above = mix(vec3(0.32, 0.34, 0.56), vec3(0.74, 0.77, 0.92), u_dawn);
  vec3 below = mix(vec3(0.24, 0.19, 0.32), vec3(0.66, 0.54, 0.54), u_dawn);
  vec3 light = mix(below, above, n.y * 0.5 + 0.5) + sunColour * sunlit;
  light += n.z * 0.035 - n.x * n.x * 0.02;
  float occlusion = 0.52 + 0.16 * float(ao[which]);
  vec3 c = paint.rgb * light * occlusion;
  if ((flags & 1) != 0) {
    float glow = 1.0 - 0.55 * u_dawn;
    c = mix(c, paint.rgb * 1.15 + vec3(0.16, 0.07, 0.0), 0.35 + 0.65 * glow);
  }
  v_colour = c;
  v_block = cell - n * 0.5;

  float away = distance(u_eye, p);
  float haze = smoothstep(u_far * 0.85, u_far * 2.1, away) * 0.55;
  haze += 0.12 * (1.0 - smoothstep(0.0, 70.0, p.y)) * smoothstep(u_far * 0.7, u_far * 1.3, away);
  v_haze = vec4(horizonColour(p - u_eye), haze);
}
`;

export const VOXEL_FRAG = `${HEAD}
in vec3 v_colour;
in vec3 v_block;
in vec4 v_haze;
out vec4 color;
void main() {
  vec3 q = fract(floor(v_block + 0.001) * 0.1031);
  q += dot(q, q.zyx + 31.32);
  float grain = fract((q.x + q.y) * q.z) - 0.5;
  color = vec4(mix(v_colour * (1.0 + grain * 0.09), v_haze.rgb, v_haze.a), 1.0);
}
`;
