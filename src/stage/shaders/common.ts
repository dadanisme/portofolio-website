export const HEAD = `#version 300 es
precision highp float;
precision highp int;
`;

/** Orbiting camera. The cloth lies on z = 0; the lamp and puppets live at z > 0. */
export const CAMERA = `
uniform vec4 u_camA;
uniform vec4 u_camB;
vec4 project(vec3 p) {
  float c = u_camA.x, s = u_camA.y, focal = u_camA.z, reach = focal * u_camA.w;
  vec3 q = p - vec3(s, 0.0, -c) * reach;
  float x = q.x * c + q.z * s;
  float depth = -q.x * s + q.z * c;
  float w = max(depth, 1.0) / focal;
  float zn = clamp(depth / (reach * 4.0), 0.0, 1.0) * 2.0 - 1.0;
  return vec4(x * u_camB.x + u_camB.z * w, -q.y * u_camB.y + u_camB.w * w, zn * w, w);
}
`;

export const LIGHT = `
uniform vec3 u_lamp;
uniform float u_power;
float lampAt(vec3 p) {
  vec3 d = u_lamp - p;
  float h = u_lamp.z;
  return u_power * h * h * h / pow(dot(d, d), 1.5);
}
`;

export const QUAD = `
in vec2 a_pos;
`;
