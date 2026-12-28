import type { Back } from '../feed/choose';

const story = {
  ring: require('../../assets/finished/story-ring.webp'), crown: require('../../assets/finished/story-crown.webp'), brown: require('../../assets/finished/story-seal-brown.webp'), gold: require('../../assets/finished/story-seal-gold.webp'),
  thorns: [require('../../assets/finished/story-thorns0.webp'), require('../../assets/finished/story-thorns1.webp'), require('../../assets/finished/story-thorns2.webp'), require('../../assets/finished/story-thorns3.webp'), require('../../assets/finished/story-thorns4.webp'), require('../../assets/finished/story-thorns5.webp')],
  rays: [require('../../assets/finished/story-rays.webp')],
};
const pixel: typeof story = {
  ring: require('../../assets/finished/pixel-ring.webp'), crown: require('../../assets/finished/pixel-crown.webp'), brown: require('../../assets/finished/pixel-seal-brown.webp'), gold: require('../../assets/finished/pixel-seal-gold.webp'),
  thorns: [require('../../assets/finished/pixel-thorns0.webp'), require('../../assets/finished/pixel-thorns1.webp'), require('../../assets/finished/pixel-thorns2.webp'), require('../../assets/finished/pixel-thorns3.webp'), require('../../assets/finished/pixel-thorns4.webp'), require('../../assets/finished/pixel-thorns5.webp')],
  rays: [require('../../assets/finished/pixel-rays0.webp'), require('../../assets/finished/pixel-rays1.webp'), require('../../assets/finished/pixel-rays2.webp'), require('../../assets/finished/pixel-rays3.webp')],
};
export const FLASH = require('../../assets/finished/pixel-flash.webp');
/** Drawn by tools/art/crowns.py. Landscapes share the block print. */
export const artOf = (back: Back): typeof story => (back === 'pixel' ? pixel : story);
export const dayName = (at: number) => { const d = new Date(at); return `${d.getDate()} ${['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'][d.getMonth()]} ${d.getFullYear()}`; };
