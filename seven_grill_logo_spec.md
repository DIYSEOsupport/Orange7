# Design Specification: Seven Grill Sports Bar (Cracked Crimson Edition)

## 1. Executive Summary
This specification documents the exact visual composition, color palette, typography, and developer implementation details for the **Seven Grill Sports Bar** logo featuring the distressed cracked-red backdrop and weathered brass relief elements.

---

## 2. Visual Anatomy & Component Breakdown

### A. Background Surface
* **Material**: Heavily distressed, flaking/cracked painted plaster or weathered rusted metal.
* **Coloration**: Deep terracotta-crimson (`#8A241E` to `#5C1410`) with dark charcoal/black fissures (`#180A09`) revealing deep texture and shadow beneath the peeling surface.
* **Lighting**: Directional top-down ambient lighting casting micro-shadows along every cracked edge.

### B. Central Medallion Emblem
* **Form**: Raised circular coin/medallion with a beveled outer rim, rendered in heavily patinated antique brass/bronze.
* **Crossed Cutlery**:
  * **Fork (Top-Left to Bottom-Right)**: Four distinct, sharp tines; weathered metallic surface; handle end stamped/engraved with a subtle numeral **`7`**.
  * **Knife (Top-Right to Bottom-Left)**: Classic steak/grill blade silhouette layered over the fork intersection; handle end stamped/engraved with a matching numeral **`7`**.
* **Central Flame**:
  * Positioned cleanly in the upper V-notch between the fork tines and knife blade.
  * **Finish**: Recessed deep crimson/oxblood enamel (`#581111` to `#7D1919`) with a bright metallic brass bevel border catching top-edge highlights.

### C. Typography Layout
* **Primary Line (`SEVEN GRILL`)**:
  * **Style**: Heavy condensed slab-serif with subtle western/industrial spurs on the vertical stems.
  * **Finish**: 3D extruded antique brass with dark pitting, surface scratches, and strong drop shadows onto the red backdrop.
* **Secondary Line (`SPORTS BAR`)**:
  * **Style**: Matching condensed slab-serif, scaled to ~65% of the primary line's height, centered directly underneath.

---

## 3. Exact Color Palette Reference

| Visual Role | Swatch Name | Hex Code | RGB | Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Backdrop Primary** | Distressed Crimson | `#8A241E` | `rgb(138, 36, 30)` | Main painted surface tone |
| **Backdrop Shadow** | Oxidized Maroon | `#4A110E` | `rgb(74, 17, 14)` | Recessed areas & vignette |
| **Crack Fissures** | Charred Umber | `#1A0908` | `rgb(26, 9, 8)` | Deep peeling texture cracks |
| **Brass Highlight** | Burnished Gold | `#D6B87A` | `rgb(214, 184, 122)` | Top bevels & specular edges |
| **Brass Midtone** | Aged Brass | `#8F7542` | `rgb(143, 117, 66)` | Main medallion & letter face |
| **Brass Patina** | Dark Olive Bronze | `#4A3D22` | `rgb(74, 61, 34)` | Tarnished recesses & shadows |
| **Emblem Flame** | Oxblood Enamel | `#631313` | `rgb(99, 19, 19)` | Recessed flame interior |

---

## 4. Web Implementation Guide (HTML & CSS)

To recreate this exact aesthetic on a website while keeping load times fast, layer the high-resolution logo asset over a matching distressed crimson backdrop, or style live headings using the CSS rules below:

```html
<section class="seven-grill-hero">
  <!-- Use transparent PNG of the brass medallion for crisp vector-like detail -->
  <img src="assets/seven-grill-medallion.png" alt="Seven Grill Crossed Cutlery Emblem" class="hero-medallion" />
  
  <div class="hero-wordmark">
    <h1 class="wordmark-main">SEVEN GRILL</h1>
    <p class="wordmark-sub">SPORTS BAR</p>
  </div>
</section>
```

```css
.seven-grill-hero {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 4rem 2rem;
  background-color: #6e1b16;
  /* Layer your cracked red texture image here */
  background-image: 
    radial-gradient(circle at center, rgba(138, 36, 30, 0.35) 0%, rgba(26, 9, 8, 0.85) 100%),
    url('assets/cracked-crimson-texture.jpg');
  background-size: cover;
  background-position: center;
  text-align: center;
}

.hero-medallion {
  width: 240px;
  height: auto;
  margin-bottom: 1.25rem;
  filter: drop-shadow(0 12px 18px rgba(0, 0, 0, 0.75));
}

.wordmark-main {
  font-family: 'Rye', 'Alfa Slab One', 'Rockwell', serif;
  font-size: clamp(2.5rem, 6vw, 4.5rem);
  font-weight: 900;
  letter-spacing: 0.06em;
  line-height: 1.05;
  margin: 0;
  text-transform: uppercase;
  background: linear-gradient(180deg, #e3c88c 0%, #9c8049 48%, #574522 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: 
    drop-shadow(0px 2px 0px #2b210e)
    drop-shadow(0px 8px 12px rgba(0, 0, 0, 0.85));
}

.wordmark-sub {
  font-family: 'Roboto Slab', 'Rockwell', serif;
  font-size: clamp(1.5rem, 3.5vw, 2.6rem);
  font-weight: 800;
  letter-spacing: 0.12em;
  line-height: 1.1;
  margin: 0.25rem 0 0 0;
  text-transform: uppercase;
  background: linear-gradient(180deg, #d6b87a 0%, #8f7542 55%, #4a3d22 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  filter: 
    drop-shadow(0px 2px 0px #261d0c)
    drop-shadow(0px 6px 10px rgba(0, 0, 0, 0.85));
}
```

---

## 5. Production Asset Checklist
* **`seven-grill-full-cracked-red.jpg`**: Master full-bleed hero banner / social profile image (`2048x2048px` or `16:9` crop).
* **`seven-grill-medallion-transparent.png`**: Isolated circular brass emblem with alpha transparency for headers, favicons, and watermarks.
* **`cracked-crimson-bg-tile.jpg`**: Seamless dark cracked red texture for full-width section backgrounds.