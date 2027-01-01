# Letters of the Count of Monterrey to the Duke of Villahermosa, 1676: a held-out test of the 1675 key

*Español: [README.es.md](README.es.md)*

*Part of the series [Ciphered letters, 1521-1841](https://github.com/coforfe/cartas-cifradas).*

## Result

**Ciphered texts studied: 2**, in volume 6 of the letters to Villahermosa (BNE Mss/2413): Loeches, 18 November 1676 (f. 252r-v), and Salamanca, 6 April 1676 (f. 147r-v). Both are in the cipher of Monterrey's 1675 letters that Cyphersolver has already read (folder `monterrey1675`), not in the all-number cipher that folder reports for the later letters.

**Checked.** Key v6 of `monterrey1675`, unchanged, deciphers both letters and matches their translations of the time. The rule, written before looking: pass at 0.80 and above all 200 shuffled keys.

| Letter | Translation of the time | Letters compared | Measure | Best shuffled | Result |
|:--|:--|:-:|:-:|:-:|:-:|
| Loeches, 18 Nov 1676 (f. 252r-v) | f. 248r | 620 | 0.826 (copy made before the translation was read); 0.835 (corrected) | 0.335 | **passed** |
| Salamanca, 6 Apr 1676 (f. 147r-v) | f. 143r-v | 1,002 | 0.864 | 0.344 | **passed** |

- Cyphersolver notice: [no. 5971](https://github.com/dbourdeau/cyphersolver/issues/5971).
- The `monterrey1675` folder said no translated letter was left unused for such a test, and that Monterrey's later letters were in an all-number cipher. These two were not used to build the key and are in the 1675 cipher.
- **New values** ([table](analisis/valores_nuevos.tsv)): *bez* = continúa (in both letters), *150* = noticia (on the folder's list of codes with no value), *111* = Francia, *113* = francés, *214* = después, *207* = aviso, *dum* = Imperio, *gi* = chi, *ga* = cha (a null in key v6), and the joined sign *3+*, a null. Except *bez*, each stands at one place in these two letters. ***ga* = cha, confirmed in another letter:** in the one of 3 July 1675 (Cyphersolver's copy, 235R, lines 12-14) the groups `ci e r ra un a ga que de ta n di fi ci l cu ra ci on` give «[en]cierra un **achaque** de tan difícil curación» (it holds an ailment so hard to cure). In the Salamanca letter the sign is clean: *ga*, in «desdichas».
- At some places the cipher says something other than the translation: in the Loeches letter, «el mayor: la una por lo que interesa…» where the translation has «el mayor mal», and «al servicio de V.E., sin embargo con la l[…]», which the translation leaves out; in the Salamanca letter, «así ahí como Italia» where the translation has «así esto». Details in the readings: [Loeches](resultados/lectura_1118.md), [Salamanca](resultados/lectura_0406.md).
- About ten lines of the Salamanca translation were seen by chance before its cipher was copied; this is recorded in the [protocol](resultados/protocolo.md).

## The reading of the Loeches letter

> … y siendo muy recíproca la mía, le repito el justo desconsuelo con que le acompaño en el abandono que me dice se le continúa, que por dos razones llega a ser el mayor: la una por lo que interesa el servicio de Su Majestad en la pérdida que amenaza a esas desamparadas provincias, y la otra por ver no tan malogrados como imposibilitados los efectos del desvelo de V.E. por el letargo en que permanece nuestra corte, en la cual anda todo tan confuso y desordenado que no me atrevo a particularizarlo a V.E., si bien no dudo que llegará a su noticia co[n harto desconsuelo] cuanto en ella pasa; con que [ta]pando los oídos a todo lo que sobre estas materias se me dice, me recojo a la soledad de mi retiro, en que me acompaña el contento de quedar, aunque in[útil] al servicio de V.E., sin embargo con la l[…] [ta]n suyo como pide mi cariño y [obligación].

In English: «… and mine being fully returned, I repeat the just grief with which I share the abandonment you tell me still goes on, which for two reasons is the greatest: the one, for what is at stake for His Majesty's service in the loss that threatens those forsaken provinces; the other, for seeing the fruits of Your Excellency's vigilance not so much thwarted as made impossible by the lethargy in which our court remains, where everything is so confused and disordered that I dare not give Your Excellency the details, though I do not doubt that all that passes there will reach you to your great grief; so, stopping my ears to all that is said to me on these matters, I withdraw to the solitude of my retreat, where I have the contentment of remaining, though useless to Your Excellency's service, nevertheless with the l[…] as much yours as my affection and obligation require.»

In brackets, what the binding or the image's watermark hides, supplied from the translation or the sense (**not verified**).

## The reading of the Salamanca letter

> … y al paso que la quedo celebrando con singular alborozo, siento el abandono que V.E. dice se le continúa, siendo la circunstancia que más aumenta el motivo de compadecerle la consideración de lo poco atendidas que son sus representaciones, en tiempo que no se ignoran las grandes prevenciones que hace la Francia principalmente contra esos Estados, y que después del escarmiento del deservicio que ha resultado a la monarquía de la forma del mando en las campañas pasadas, no se trate de soltar a V.E. las manos para que su celo y actividad logren en la próxima venidera los buenos sucesos que solicita con tanto desvelo. [Ma] muy misteriosa considero la aceleración con que franceses publican querer enviar sus plenipotenciarios al lugar del congreso, pues aunque los malos sucesos que se van continuando a la Suecia [en] el Imperio les pudieran inclinar a ello, no tienen para conmigo el crédito de tan compasivos que, reconoci[endo] el mal semblante de nuestros negocios así ahí como en Italia, y sobre todo la poca aplicación que hay en Ma[drid] para remediarlos, quieran acudir a [asiste]ncia ajena, pudiendo ellos lo[gra]r sus conveniencias propi[as] en la continuación de la guerra, para [lo] cual somos los primeros que les facilitamos su intento, pues en la salida de nuestro plenipo[tenci]ario se camina en Madrid tan a pie de plomo como V.E. lo entenderá por los avisos que de allí se le enviaren. [Con] que soy del mismo parecer que V.E. de que nuestros enemigos procurarán [hacerno]s el blanco del odio de nuestros mismos aliados, lo cual [y qui]zá desdichas mayores se puede recelar que pronostica el co[meta] que dicen se vee en Madrid. Yo esto[y] contento de no registrar tan de cerca los pasos que la[s va]n facilitando.

In English: «… and while I rejoice at it with singular delight, I regret the abandonment that Your Excellency says still goes on; what most increases my reason to pity you is to consider how little heed is paid to your representations, at a time when the great preparations that France is making, above all against those States, are well known, and that after the lesson of the harm done to the monarchy by the form of command in the past campaigns, no one thinks of freeing Your Excellency's hands so that your zeal and activity may win, in the coming campaign, the good successes you seek with such care. I find very mysterious the haste with which the French announce that they will send their plenipotentiaries to the place of the congress; for though the reverses that Sweden keeps suffering in the Empire might incline them to it, I do not credit them with so much compassion that, seeing the poor state of our affairs there as in Italy, and above all how little is done in Madrid to remedy them, they should seek outside help, when they can gain their own ends by continuing the war; and we are the first to smooth their way, for the departure of our plenipotentiary moves in Madrid with leaden feet, as Your Excellency will learn from the reports sent from there. So I am of Your Excellency's opinion that our enemies will try to make us the target of the hatred of our own allies, which, and perhaps greater misfortunes, may be feared as foretold by the comet they say is seen in Madrid. I am content not to watch so closely the steps that are bringing them on.»

## The letters

Monterrey, out of office (at Salamanca in April, retired at Loeches in November), writes to Villahermosa, governor of the Spanish Netherlands, who complains that Madrid has abandoned him. In April he fears the French preparations, mistrusts the French haste to send plenipotentiaries to the congress (Nijmegen: **inferred**) and blames Madrid, which «moves with leaden feet». In November the provinces are being lost and the court is asleep.

## The key (Cyphersolver's)

Written syllables standing for other syllables (*sa* = ma, *te* = en, *em* = se, *on* = co), one- and two-digit numbers for syllables (3 = n, 46 = de, 60 = la), numbers and groups for words (167 = servicio, 171 = S.M., *man* = razón, *bur* = bien, 208 = aunque), z = que, N repeating the group before it, and vowel signs after a code word. The key is by Daniel Bourdeau's agents, with Andrew Beling's witnesses and Brice Dudout's lead: [targets/monterrey1675](https://github.com/dbourdeau/cyphersolver/tree/main/targets/monterrey1675).

## Method

1. Protocol written before the copy ([protocol](resultados/protocolo.md)).
2. Cipher copied by hand by the shape of each sign and committed before the translation's cipher part was read ([copy](transcripcion/cifra_1118_antes.txt)); then four corrections made by looking at the image again ([corrections](transcripcion/correcciones.md)).
3. Test: letters of the translation that the key reproduces in order, against 200 shuffled keys ([script](analisis/prueba.py)).
4. Reading with the key and the translation, with every difference.

The Loeches letter was done first and whole; the Salamanca letter after it, under the same protocol.

## Files

- `transcripcion/`: copies of the cipher and of the translation, and corrections.
- `analisis/`: scripts (`python3 -I analisis/prueba.py . 1118 "le repito" "obligacion"` and `python3 -I analisis/prueba.py . 0406 "y al" "facilit"`) and new values. Key v6 is read from a local copy that is not in git (see sources).
- `resultados/`: protocol, test, decodes and reading.
- Sources: [datos/PROCEDENCIA.md](datos/PROCEDENCIA.md). The images were only viewed in the BNE viewer (CC BY 4.0); none was downloaded.

## Credits and licence

Copies, test and reading: Carlos Ortega (coforfe) with Claude, 1 January 2027. Key v6: Daniel Bourdeau's agents, Andrew Beling and Brice Dudout (Cyphersolver). Images: Biblioteca Nacional de España. Text and data: CC BY 4.0. Code: licence in [LICENSE](LICENSE).
