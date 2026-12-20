# Strategy

One frame, one joke, readable at thumbnail size:

- The cat's face fills the center: huge innocent eyes glancing at the
  viewer, raised brows, tiny open mouth — denial before any caption.
- One paw stays planted on an oversized red DELETE key, the extra gag:
  it is not just caught, it is caught erasing the evidence.
- The other paw is raised beside its face in a theatrical
  "wasn't me" gesture, so the reaction reads instantly.
- The monitor behind it glows teal with large, legible gibberish rows
  (`asdfghjkl;`, `qwertyuiop[]`, `zxcvbnm,,,,....`, `!!!!????####`),
  one line highlighted, so the crime scene is clear at small size.
- Loose keys pop off the keyboard near the guilty paw for motion.
- Warm lamp light on orange fur against the cool screen glow keeps the
  cat the brightest, fastest-reading shape in the frame.

The picture is generated once, quantized to a 256-color PNG
(1024x1024, under 1 MiB), and shipped as `entry.png`; `main.py`
copies it to the output directory with the standard library only,
so every run writes exactly the same image.
