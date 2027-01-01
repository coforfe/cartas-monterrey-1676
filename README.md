# Letters of the Count of Monterrey to the Duke of Villahermosa, 1676: a held-out test of the 1675 key

*Español: [README.es.md](README.es.md)*

*Part of the series [Ciphered letters, 1521-1841](https://github.com/coforfe/cartas-cifradas).*

## Result

**Ciphered texts studied: 2**, in volume 6 of the letters to Villahermosa (BNE Mss/2413): Loeches, 18 November 1676 (f. 252r-v), and Salamanca, 6 April 1676 (f. 147r-v). Both are in the cipher of Monterrey's 1675 letters that Cyphersolver has already read (folder `monterrey1675`), not in the all-number cipher that folder reports for the later letters.

**Loeches, 18 November 1676: done.**
- **Checked.** Key v6 of `monterrey1675`, unchanged, deciphers the letter and matches its translation of the time (f. 248r) in **0.835** of the letters (0.826 on the copy made before the translation was read). The best of 200 shuffled keys reaches 0.335. The rule, written beforehand: pass at 0.80 and above every shuffled key. **Passed** ([test](resultados/prueba_1118.md)).
- Cyphersolver notice: [no. 5971](https://github.com/dbourdeau/cyphersolver/issues/5971).
- The `monterrey1675` folder said no translated letter was left unused for such a test. This letter was not used to build the key.
- **Two new values** for the key, each at one place ([table](analisis/valores_nuevos.tsv)): *bez* = continúa and *150* = noticia. 150 was on that folder's list of codes with no value.
- At two places the cipher says something other than the translation of the time: «el mayor: la una por lo que interesa…», where the translation has «el mayor mal», and «al servicio de V.E., sin embargo con la l[…]», which the translation leaves out. Details in the [reading](resultados/lectura_1118.md).

**Salamanca, 6 April 1676: in progress.** The cipher runs to about 54 lines. Its translation seems to be on f. 144v (image 150, left). About ten lines of that page were seen by chance before the cipher was copied; this is recorded in the [protocol](resultados/protocolo.md).

## The reading of the Loeches letter

> … y siendo muy recíproca la mía, le repito el justo desconsuelo con que le acompaño en el abandono que me dice se le continúa, que por dos razones llega a ser el mayor: la una por lo que interesa el servicio de Su Majestad en la pérdida que amenaza a esas desamparadas provincias, y la otra por ver no tan malogrados como imposibilitados los efectos del desvelo de V.E. por el letargo en que permanece nuestra corte, en la cual anda todo tan confuso y desordenado que no me atrevo a particularizarlo a V.E., si bien no dudo que llegará a su noticia co[n harto desconsuelo] cuanto en ella pasa; con que [ta]pando los oídos a todo lo que sobre estas materias se me dice, me recojo a la soledad de mi retiro, en que me acompaña el contento de quedar, aunque in[útil] al servicio de V.E., sin embargo con la l[…] [ta]n suyo como pide mi cariño y [obligación].

In English: «… and mine being fully returned, I repeat the just grief with which I share the abandonment you tell me still goes on, which for two reasons is the greatest: the one, for what is at stake for His Majesty's service in the loss that threatens those forsaken provinces; the other, for seeing the fruits of Your Excellency's vigilance not so much thwarted as made impossible by the lethargy in which our court remains, where everything is so confused and disordered that I dare not give Your Excellency the details, though I do not doubt that all that passes there will reach you to your great grief; so, stopping my ears to all that is said to me on these matters, I withdraw to the solitude of my retreat, where I have the contentment of remaining, though useless to Your Excellency's service, nevertheless with the l[…] as much yours as my affection and obligation require.»

In brackets, what the binding or the image's watermark hides, supplied from the translation or the sense (**not verified**).

Monterrey, out of office and retired at Loeches, writes to Villahermosa, governor of the Spanish Netherlands, who complains that Madrid has abandoned him: the provinces are being lost and the court is asleep.

## The key (Cyphersolver's)

Written syllables standing for other syllables (*sa* = ma, *te* = en, *em* = se, *on* = co), one- and two-digit numbers for syllables (3 = n, 46 = de, 60 = la), numbers and groups for words (167 = servicio, 171 = S.M., *man* = razón, *bur* = bien, 208 = aunque), z = que, N repeating the group before it, and vowel signs after a code word. The key is by Daniel Bourdeau's agents, with Andrew Beling's witnesses and Brice Dudout's lead: [targets/monterrey1675](https://github.com/dbourdeau/cyphersolver/tree/main/targets/monterrey1675).

## Method

1. Protocol written before the copy ([protocol](resultados/protocolo.md)).
2. Cipher copied by hand by the shape of each sign and committed before the translation's cipher part was read ([copy](transcripcion/cifra_1118_antes.txt)); then four corrections made by looking at the image again ([corrections](transcripcion/correcciones.md)).
3. Test: letters of the translation that the key reproduces in order, against 200 shuffled keys ([script](analisis/prueba.py)).
4. Reading with the key and the translation, with every difference ([reading](resultados/lectura_1118.md)).

## Files

- `transcripcion/`: copies of the cipher and of the translation, and corrections.
- `analisis/`: scripts (`python3 -I analisis/prueba.py . 1118 "le repito" "obligacion"`) and new values. Key v6 is read from a local copy that is not in git (see sources).
- `resultados/`: protocol, test, decodes and reading.
- Sources: [datos/PROCEDENCIA.md](datos/PROCEDENCIA.md). The images were only viewed in the BNE viewer (CC BY 4.0); none was downloaded.

## Credits and licence

Copies, test and reading: Carlos Ortega (coforfe) with Claude, 1 January 2027. Key v6: Daniel Bourdeau's agents, Andrew Beling and Brice Dudout (Cyphersolver). Images: Biblioteca Nacional de España. Text and data: CC BY 4.0. Code: licence in [LICENSE](LICENSE).
