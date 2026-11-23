/**
 * Authored Stage 12 scenic illustration; explicitly fictional and decorative.
 * Never use this image for a scored geography hit target or source claim.
 * The original SVG and reproducible grain-render source are in public/art and tools/.
 */
export function WorldArtwork({ variant = 'hero' }: { variant?: 'hero' | 'strip' }) {
  return (
    <img
      className={`world-art world-art--${variant} stage12-world-art`}
      src="/art/stage12_city_tram.webp"
      width={1280}
      height={680}
      alt=""
      aria-hidden="true"
      decoding="async"
      fetchPriority={variant === 'hero' ? 'high' : 'auto'}
    />
  );
}
