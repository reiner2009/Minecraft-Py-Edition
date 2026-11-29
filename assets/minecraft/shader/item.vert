#version 120

attribute vec3 position;
attribute vec2 texCoord;
attribute vec3 aNormal;

varying vec2 vTexCoord;

uniform mat4 projection;
uniform mat4 model;

void main() {
    gl_Position = projection * model * vec4(position, 1.0);
    vTexCoord = texCoord;
}
