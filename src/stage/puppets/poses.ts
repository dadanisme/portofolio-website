/** Standing poses in degrees, as the figures were drawn. */
export const POSES: Record<string, Record<string, number>> = {
  ksatria: {
    armF_upper: -30,
    armF_fore: -75,
    armR_upper: 28,
    armR_fore: -105,
    keris: -7,
  },
  satria: { armF_upper: 28, armF_fore: -70, armR_upper: -60, armR_fore: -40 },
  cakil: { armF_upper: -20, armF_fore: -108, armR_upper: 62, armR_fore: 48 },
  gembrot: { armF_upper: -78, armF_fore: -52, armR_upper: 52, armR_fore: 35 },
  kembar: {
    armF_upper: -42,
    armF_fore: -58,
    armR_upper: 55,
    armR_fore: 45,
    gada: -45,
    headL: -5,
    headR: 5,
  },
  guru: { armF_upper: -34, armF_fore: -72, armR_upper: 48, armR_fore: -22 },
  siswa: { armF_upper: 78, armF_fore: 74 },
  keluarga: { arm: -102 },
};

/** Units from the ground to the top of each figure. */
export const TALL: Record<string, number> = {
  ksatria: 1205,
  satria: 1183,
  cakil: 962,
  gembrot: 811,
  kembar: 1150,
  guru: 1160,
  siswa: 657,
  celeng: 497,
  keluarga: 675,
};
