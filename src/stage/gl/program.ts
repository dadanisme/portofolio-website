export interface Program {
  handle: WebGLProgram;
  use(): void;
  at(name: string): WebGLUniformLocation | null;
}

function compile(gl: WebGL2RenderingContext, type: number, source: string) {
  const shader = gl.createShader(type)!;
  gl.shaderSource(shader, source);
  gl.compileShader(shader);
  return shader;
}

export function createProgram(
  gl: WebGL2RenderingContext,
  vert: string,
  frag: string,
  attributes: string[] = ["a_pos"]
): Program {
  const handle = gl.createProgram()!;
  const vs = compile(gl, gl.VERTEX_SHADER, vert);
  const fs = compile(gl, gl.FRAGMENT_SHADER, frag);
  gl.attachShader(handle, vs);
  gl.attachShader(handle, fs);
  attributes.forEach((name, i) => gl.bindAttribLocation(handle, i, name));
  gl.linkProgram(handle);
  if (!gl.getProgramParameter(handle, gl.LINK_STATUS) && !gl.isContextLost()) {
    const log = [vs, fs].map((s) => gl.getShaderInfoLog(s)).join("\n");
    throw new Error(`Shader failed: ${gl.getProgramInfoLog(handle)}\n${log}`);
  }
  gl.deleteShader(vs);
  gl.deleteShader(fs);
  const cache = new Map<string, WebGLUniformLocation | null>();
  return {
    handle,
    use: () => gl.useProgram(handle),
    at(name) {
      if (!cache.has(name))
        cache.set(name, gl.getUniformLocation(handle, name));
      return cache.get(name)!;
    },
  };
}
