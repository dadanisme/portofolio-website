import { CAMERA, HEAD, QUAD } from "./common";

/** Camera-facing sprite: 0 = soft halo, 1 = flame, 2 = drifting speck. */
export const glowVert = `${HEAD}${QUAD}${CAMERA}
uniform vec3 u_at;
uniform vec2 u_size;
out vec2 v_q;
void main() {
  v_q = a_pos * 2.0 - 1.0;
  vec4 c = project(u_at);
  gl_Position = c + vec4(v_q.x * u_size.x * u_camB.x, -v_q.y * u_size.y * u_camB.y, 0.0, 0.0);
}`;

export const glowFrag = `${HEAD}
in vec2 v_q;
uniform sampler2D u_noise;
uniform vec4 u_colour;
uniform float u_kind;
uniform float u_time;
out vec4 o;
void main() {
  float a;
  vec3 c = u_colour.rgb;
  if (u_kind < 0.5) {
    float r = length(v_q);
    a = pow(max(1.0 - r, 0.0), 2.6);
  } else if (u_kind < 1.5) {
    vec2 q = v_q;
    float up = (1.0 - q.y) * 0.5;
    q.x += (texture(u_noise, vec2(q.x * 0.1, up * 0.35 + u_time * 0.55)).g - 0.5) * up * 0.95;
    float body = 0.62 * sqrt(max(1.0 - up, 0.0)) * smoothstep(0.0, 0.22, up);
    float d = abs(q.x) / max(body, 0.001);
    a = 1.0 - smoothstep(0.55, 1.0, d);
    c = mix(vec3(1.0, 0.42, 0.08), vec3(1.0, 0.93, 0.66), smoothstep(0.75, 0.05, d) * (1.0 - up * 0.55));
    c = mix(c, vec3(0.35, 0.5, 1.0), smoothstep(0.16, 0.02, up) * 0.5);
  } else {
    a = 1.0 - smoothstep(0.2, 1.0, length(v_q));
  }
  o = vec4(c * a * u_colour.a, 0.0);
}`;
