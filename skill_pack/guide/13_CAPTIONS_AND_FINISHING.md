# 13. Captions, title, finishing

`finish.py` takes each drawn picture and does, in this order: bending of air → painted light and effects → colour of the place → glow → rays, flashes → impact frames → grain, vignette → captions → card. Then scales 120 % down to 1080x1920.

## Captions

- One to three words at a time, at the moment they are spoken, from the timing of the voice.
- Pop in from .8 to 1.08 to 1.0 size within .1 s. Then still.
- Heavy rounded italic, white, thick dark outline, soft shadow. Each speaker has a slightly tinted white (`WHO`).
- **Key words yellow:** the one that carries the meaning (`KEYW`). About one in five.
- Position 74 to 82 % of the height, centred, at most two lines.
- "..." and "?" and "!" stay. Never join the end of one sentence to the beginning of the next.
- No captions over the title card or over impact frames for longer than those pictures.
- Spelling as in the script, even if the voice got a phonetic one.

## Title card

`TITLE=("FALLEN","STAR","EPISODE 5","THE NAME")` in `script.py`. Gold letters appear out of the dark (.5 s), stay 2 s, "TO BE CONTINUED...", fade. Cinzel fonts are included. Digits 1 and 10 are hard to read in that font: write "EPISODE ONE" or test it. The card's beat must last until the end of the film, or it pops back after fading.

## Colour

One grade for each place (`PLACE`), little: slightly darker shadows with the cool colour, highlights with the warm one. `KEEP` holds saturated reds and golds that the view transform washes out. Same person must have the same skin in two neighbouring shots.

Glow only from the brightest things. Grain .5 to 1 %, moves every picture. Vignette weak.

## Black, flash, cuts

Hard cut to black before the card, with sound cut too: .3 to .5 s. White flash 1 to 2 pictures, never 5. A fade out only at the very end.

## The file

`join`: H.264 slow crf 19 maxrate 14M, yuv420p, 60 FPS, AAC 256k, faststart. A 2:45 film is about 200 to 300 MB. Above 400 MB: maxrate 7.5M.

Also useful for the owner: a cover picture (the best frame without caption, 1080x1920), a one-line description, music credits.
