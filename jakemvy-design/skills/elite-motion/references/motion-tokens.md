# Example motion tokens

Starting values. Tune them for your product and keep them in one place.

| Token | Value | Use |
|---|---|---|
| tap | 160 ms | Press and toggle |
| panel | 320 ms | Drawer and dialog |
| page | 560 ms | Page or shared element move |
| stagger | 40 ms | Gap between items |
| ease-out | cubic-bezier(0.2, 0.8, 0.2, 1) | Things entering |
| ease-in-out | cubic-bezier(0.65, 0, 0.35, 1) | Things moving |

## In CSS

```css
:root { --tap: 160ms; --panel: 320ms; --page: 560ms; --ease-out: cubic-bezier(0.2, 0.8, 0.2, 1); }

.panel { transform: translateX(-100%); opacity: 0; transition: transform var(--panel) var(--ease-out), opacity var(--panel) var(--ease-out); }
.panel.open { transform: none; opacity: 1; }

@media (prefers-reduced-motion: reduce) {
  .panel { transform: none; transition: opacity var(--tap) linear; }
}
```

The fallback keeps the fade, so people still see that something changed.
