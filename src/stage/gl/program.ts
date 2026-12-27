export interface Program {
  handle: WebGLProgram;
  /** True once the driver is done. Throws when the shader is broken. */
  ready(): boolean;
  use(): void;
  at(name: string): WebGLUniformLocation | null;
}

const waiting = new WeakMap<WebGL2RenderingContext, Program[]>();
const pause = () => new Promise<void>((done) => setTimeout(done, 8));

/** Resolves when every program is built, without holding up the page. */
export async function compiled(gl: WebGL2RenderingContext) {
  const queue = waiting.get(gl) ?? [];
  while (queue.length) {
    if (queue[0].ready()) queue.shift();
    await pause();
  }
}

function compile(gl: WebGL2RenderingContext, type: number, source: string) {
  const shader = gl.createShader(type)!;
  gl.shaderSource(shader, source);
  gl.compileShader(shader);
  return shader;
}

/** Starts to build a program. Ask `ready` or `compiled` before using it. */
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
  const parallel = gl.getExtension("KHR_parallel_shader_compile");
  const cache = new Map<string, WebGLUniformLocation | null>();
  let done = false;

  const program: Program = {
    handle,
    ready() {
      if (done) return true;
      const state = parallel?.COMPLETION_STATUS_KHR;
      if (state && !gl.getProgramParameter(handle, state)) return false;
      const linked = gl.getProgramParameter(handle, gl.LINK_STATUS);
      if (!linked && !gl.isContextLost()) {
        const log = [vs, fs].map((s) => gl.getShaderInfoLog(s)).join("\n");
        throw new Error(
          `Shader failed: ${gl.getProgramInfoLog(handle)}\n${log}`
        );
      }
      gl.deleteShader(vs);
      gl.deleteShader(fs);
      return (done = true);
    },
    use: () => gl.useProgram(handle),
    at(name) {
      if (!cache.has(name))
        cache.set(name, gl.getUniformLocation(handle, name));
      return cache.get(name)!;
    },
  };
  waiting.set(gl, [...(waiting.get(gl) ?? []), program]);
  return program;
}
