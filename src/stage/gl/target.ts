export interface Target {
  texture: WebGLTexture;
  width: number;
  height: number;
  resize(width: number, height: number): void;
  bind(): void;
}

export function createTarget(gl: WebGL2RenderingContext): Target {
  const texture = gl.createTexture()!;
  const frame = gl.createFramebuffer()!;
  const target: Target = {
    texture,
    width: 0,
    height: 0,
    resize(width, height) {
      if (width === target.width && height === target.height) return;
      target.width = width;
      target.height = height;
      gl.bindTexture(gl.TEXTURE_2D, texture);
      gl.texImage2D(
        gl.TEXTURE_2D,
        0,
        gl.RGBA8,
        width,
        height,
        0,
        gl.RGBA,
        gl.UNSIGNED_BYTE,
        null
      );
      for (const key of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T])
        gl.texParameteri(gl.TEXTURE_2D, key, gl.CLAMP_TO_EDGE);
      for (const key of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER])
        gl.texParameteri(gl.TEXTURE_2D, key, gl.LINEAR);
      gl.bindFramebuffer(gl.FRAMEBUFFER, frame);
      gl.framebufferTexture2D(
        gl.FRAMEBUFFER,
        gl.COLOR_ATTACHMENT0,
        gl.TEXTURE_2D,
        texture,
        0
      );
    },
    bind() {
      gl.bindFramebuffer(gl.FRAMEBUFFER, frame);
      gl.viewport(0, 0, target.width, target.height);
    },
  };
  return target;
}
