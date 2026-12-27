import { CAMERA, HEAD, LIGHT, QUAD } from "./common";

export const clothVert = `${HEAD}${QUAD}${CAMERA}
uniform vec4 u_rect;
uniform float u_lift;
out vec2 v_p;
void main() {
  vec2 p = u_rect.xy + a_pos * u_rect.zw;
  v_p = p;
  gl_Position = project(vec3(p.x, p.y - u_lift, 0.0));
}`;

export const clothFrag = `${HEAD}${LIGHT}
in vec2 v_p;
uniform sampler2D u_shadow;
uniform sampler2D u_noise;
uniform sampler2D u_batik;
uniform vec4 u_rect;
uniform vec2 u_half;
uniform vec3 u_ramp[5];
uniform vec4 u_dye;
uniform vec4 u_ripple[3];
uniform vec4 u_spot;
uniform vec2 u_hem;
uniform float u_time;
uniform float u_px;
out vec4 o;

vec3 ramp(float e) {
  float x = clamp(e, 0.0, 1.0) * 4.0;
  int i = int(min(floor(x), 3.0));
  return mix(u_ramp[i], u_ramp[i + 1], smoothstep(0.0, 1.0, x - float(i)));
}

void main() {
  vec2 p = v_p;
  float swell = 0.0;
  for (int i = 0; i < 3; i++) {
    vec4 r = u_ripple[i];
    if (r.w <= 0.0) continue;
    vec2 d = p - r.xy;
    float dist = length(d) + 0.001;
    float wave = sin((dist - r.z * 900.0) * 0.022) * exp(-abs(dist - r.z * 900.0) * 0.009) * exp(-r.z * 2.4) * r.w;
    p += d / dist * wave * 9.0;
    swell += wave;
  }
  vec4 broad = texture(u_noise, p * 0.00042 + vec2(u_time * 0.004, 0.0));
  float e = lampAt(vec3(p, 0.0));
  e *= 0.95 + 0.1 * broad.r + swell * 0.22;
  float spot = u_spot.w * exp(-dot(p - u_spot.xy, p - u_spot.xy) / (u_spot.z * u_spot.z));
  e += spot * 0.4;

  vec3 col = ramp(e);

  vec2 grid = p * u_px;
  float warp = texture(u_noise, grid * vec2(0.31, 0.006)).b;
  float weft = texture(u_noise, grid * vec2(0.006, 0.31)).b;
  float weave = (warp + weft - 1.0);
  col *= 1.0 + weave * 0.13;

  if (u_dye.w > 0.0) {
    float edge = texture(u_noise, p * 0.0011).g * 0.55 + texture(u_noise, p * 0.006).b * 0.12;
    float d = length((p - u_dye.xy) * vec2(0.82, 1.0)) - u_dye.z * (0.62 + edge);
    float wet = u_dye.w * (1.0 - smoothstep(-26.0, 10.0, d));
    float rim = u_dye.w * smoothstep(-90.0, -6.0, d) * (1.0 - smoothstep(-6.0, 14.0, d));
    vec4 b = texture(u_batik, p / 620.0);
    float crack = smoothstep(0.5, 0.52, texture(u_noise, p * 0.0031).g) * (1.0 - smoothstep(0.52, 0.545, texture(u_noise, p * 0.0031).g));
    vec3 cloth = mix(vec3(0.045, 0.085, 0.3), vec3(0.42, 0.17, 0.05), b.g);
    cloth = mix(cloth, vec3(1.0, 0.9, 0.66), b.r * (1.0 - crack * 0.6));
    vec3 dyed = cloth * (0.3 + 1.5 * clamp(e, 0.0, 1.15)) * (1.0 + weave * 0.16);
    col = mix(col, dyed, wet);
    col *= 1.0 - rim * 0.35;
  }

  vec2 suv = vec2(p.x / u_half.x, -p.y / u_half.y) * 0.5 + 0.5;
  vec3 t = texture(u_shadow, suv).rgb;
  vec3 dark = vec3(0.075, 0.026, 0.012) * (0.6 + 0.7 * e);
  col = col * t + dark * (1.0 - t);

  float top = v_p.y - u_rect.y;
  float bottom = u_rect.y + u_rect.w - v_p.y;
  float side = min(v_p.x - u_rect.x, u_rect.x + u_rect.z - v_p.x);
  float inHem = max(1.0 - smoothstep(u_hem.x - 1.0, u_hem.x + 1.0, min(top, bottom)), 1.0 - smoothstep(u_hem.y - 1.0, u_hem.y + 1.0, side));
  float stitch = step(0.45, fract((abs(v_p.x) + abs(v_p.y)) / 9.0)) * (1.0 - smoothstep(0.6, 1.4, abs(min(top, bottom) - u_hem.x + 5.0)));
  vec3 hem = vec3(0.55, 0.07, 0.05) * (0.25 + 1.1 * e) * (1.0 + weave * 0.2) + stitch * 0.12;
  col = mix(col, hem, inHem);

  float dither = texture(u_noise, gl_FragCoord.xy / 256.0).a - 0.5;
  o = vec4(col + dither * 0.012, 1.0);
}`;
