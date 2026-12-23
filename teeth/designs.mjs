const T = (x, z, o = {}) => ({ x, z, bx: 8, tx: 1.2, wz: 8, tz: 1.2, d: 7, ...o }), R = (x, o = {}) => ({ x, z: 0, bx: 8, tx: 1.2, wz: 99, tz: 99, d: 7, ...o });
const v4 = o => [T(0, 9, o), T(16, 1.5, o)], ribs = (p, o) => Array.from({ length: 32 / p }, (_, i) => R(i * p, o));
export const designs = {
  flat: [], v4: v4(), 'v4 shallow 4': v4({ d: 4, bx: 5.2, wz: 5.2 }), 'v4 deep 10': v4({ d: 10, bx: 11.2, wz: 11.2 }),
  'v4 dense x2': [T(0, 9), T(16, 1.5), T(8, 1.5), T(24, 9)], 'v4 sparse /2': [T(0, 9)], 'v4 hooked': v4({ rake: 3, bx: 9 }), 'v4 blunt tip 3': v4({ tx: 3, tz: 3, bx: 10, wz: 10 }),
  'ribs p16': ribs(16), 'ribs p8': ribs(8, { bx: 6 }), 'ribs p32': ribs(32), 'ribs p16 hooked': ribs(16, { rake: 3 }), 'ribs p16 blunt 3': ribs(16, { tx: 3 }), 'ribs p16 deep 10': ribs(16, { d: 10, bx: 9 }), 'ribs p8 blunt 3': ribs(8, { bx: 6, tx: 3 }),
  'fins p8': ribs(8, { bx: 3, tx: 2 }), 'fins p16': ribs(16, { bx: 3, tx: 2 }), 'fins p16 deep 10': ribs(16, { d: 10, bx: 4, tx: 2 }),
};
export const carpets = { low6: { pile: 6, EI: 1.5 }, med10: { pile: 10, EI: 4 }, plush15: { pile: 15, EI: 9 } };
