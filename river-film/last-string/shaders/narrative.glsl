uniform float openDrape;
uniform float warmth,curtainGap,progressFrost,burstTime,crackLine,tearSilk,wineStain,gateOpen,liquid,penProgress,blueWet,tornPin,cheek;
uniform vec3 birdAt,merchantShift,visitorShift;
uniform sampler2D nacre,manuscript;
uniform float horseIndex;
uniform mat4 playerBones[9];
uniform vec3 penAt;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
