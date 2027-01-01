# Cartas del conde de Monterrey al duque de Villahermosa, 1676: prueba apartada de la clave de 1675

*English: [README.md](README.md)*

*Forma parte de la serie [Cartas en clave, 1521-1841](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).*

## Resultado

**Textos en clave estudiados: 2**, en el tomo 6 de las cartas a Villahermosa (BNE Mss/2413): Loeches, 18 de noviembre de 1676 (f. 252r-v), y Salamanca, 6 de abril de 1676 (f. 147r-v). Los dos están en la cifra de las cartas de Monterrey de 1675 que Cyphersolver ya tiene leída (carpeta `monterrey1675`), no en la cifra toda de números que esa carpeta da para las cartas posteriores.

**Comprobado.** La clave v6 de `monterrey1675`, sin cambiarla, descifra las dos cartas y coincide con sus traducciones de la época. La regla, escrita antes de mirar: aprobar con 0,80 y por encima de las 200 claves barajadas.

| Carta | Traducción de la época | Letras cotejadas | Medida | Mejor barajada | Resultado |
|:--|:--|:-:|:-:|:-:|:-:|
| Loeches, 18-11-1676 (f. 252r-v) | f. 248r | 620 | 0,826 (copia anterior a la traducción); 0,835 (corregida) | 0,335 | **aprobada** |
| Salamanca, 6-4-1676 (f. 147r-v) | f. 143r-v | 1.002 | 0,864 | 0,344 | **aprobada** |

- Aviso a Cyphersolver: [n.º 5971](https://github.com/dbourdeau/cyphersolver/issues/5971).
- La carpeta `monterrey1675` decía que no quedaba ninguna carta con traducción sin usar para una prueba así, y que las cartas posteriores de Monterrey iban en una cifra toda de números. Estas dos no se usaron para hacer la clave y van en la cifra de 1675.
- **Valores nuevos** ([tabla](analisis/valores_nuevos.tsv)): *bez* = continúa (en las dos cartas), *150* = noticia (estaba entre sus códigos sin valor), *111* = Francia, *113* = francés, *214* = después, *207* = aviso, *dum* = Imperio, *gi* = chi, *ga* = cha (en la clave v6, nulo) y el signo unido *3+*, nulo. Salvo *bez*, cada uno sale en un solo sitio en estas dos cartas. ***ga* = cha, confirmado en otra carta:** en la del 3 de julio de 1675 (copia de Cyphersolver, 235R, líneas 12-14) los grupos `ci e r ra un a ga que de ta n di fi ci l cu ra ci on` dan «[en]cierra un **achaque** de tan difícil curación». En la de Salamanca el signo está limpio: *ga*, en «desdichas».
- La cifra dice a veces algo distinto de la traducción: en Loeches, «el mayor: la una por lo que interesa…» donde la traducción pone «el mayor mal», y «al servicio de V.E., sin embargo con la l[…]», que la traducción se salta; en Salamanca, «así ahí como Italia» donde la traducción pone «así esto». Detalle en las lecturas: [Loeches](resultados/lectura_1118.md), [Salamanca](resultados/lectura_0406.md).
- Unas diez líneas de la traducción de Salamanca se vieron por azar antes de copiar su cifra; queda dicho en el [protocolo](resultados/protocolo.md).

## La lectura de Loeches

> … y siendo muy recíproca la mía, le repito el justo desconsuelo con que le acompaño en el abandono que me dice se le continúa, que por dos razones llega a ser el mayor: la una por lo que interesa el servicio de Su Majestad en la pérdida que amenaza a esas desamparadas provincias, y la otra por ver no tan malogrados como imposibilitados los efectos del desvelo de V.E. por el letargo en que permanece nuestra corte, en la cual anda todo tan confuso y desordenado que no me atrevo a particularizarlo a V.E., si bien no dudo que llegará a su noticia co[n harto desconsuelo] cuanto en ella pasa; con que [ta]pando los oídos a todo lo que sobre estas materias se me dice, me recojo a la soledad de mi retiro, en que me acompaña el contento de quedar, aunque in[útil] al servicio de V.E., sin embargo con la l[…] [ta]n suyo como pide mi cariño y [obligación].

Entre corchetes, lo tapado por la encuadernación o por la marca de agua de la imagen, completado con la traducción o el sentido (**no verificado**).

## La lectura de Salamanca

> … y al paso que la quedo celebrando con singular alborozo, siento el abandono que V.E. dice se le continúa, siendo la circunstancia que más aumenta el motivo de compadecerle la consideración de lo poco atendidas que son sus representaciones, en tiempo que no se ignoran las grandes prevenciones que hace la Francia principalmente contra esos Estados, y que después del escarmiento del deservicio que ha resultado a la monarquía de la forma del mando en las campañas pasadas, no se trate de soltar a V.E. las manos para que su celo y actividad logren en la próxima venidera los buenos sucesos que solicita con tanto desvelo. [Ma] muy misteriosa considero la aceleración con que franceses publican querer enviar sus plenipotenciarios al lugar del congreso, pues aunque los malos sucesos que se van continuando a la Suecia [en] el Imperio les pudieran inclinar a ello, no tienen para conmigo el crédito de tan compasivos que, reconoci[endo] el mal semblante de nuestros negocios así ahí como en Italia, y sobre todo la poca aplicación que hay en Ma[drid] para remediarlos, quieran acudir a [asiste]ncia ajena, pudiendo ellos lo[gra]r sus conveniencias propi[as] en la continuación de la guerra, para [lo] cual somos los primeros que les facilitamos su intento, pues en la salida de nuestro plenipo[tenci]ario se camina en Madrid tan a pie de plomo como V.E. lo entenderá por los avisos que de allí se le enviaren. [Con] que soy del mismo parecer que V.E. de que nuestros enemigos procurarán [hacerno]s el blanco del odio de nuestros mismos aliados, lo cual [y qui]zá desdichas mayores se puede recelar que pronostica el co[meta] que dicen se vee en Madrid. Yo esto[y] contento de no registrar tan de cerca los pasos que la[s va]n facilitando.

## Las cartas

Monterrey, apartado del gobierno (en Salamanca en abril, retirado en Loeches en noviembre), escribe a Villahermosa, gobernador de los Países Bajos, que se queja de que Madrid le abandona. En abril teme los preparativos de Francia, desconfía de la prisa francesa por mandar plenipotenciarios al congreso (el de Nimega: **inferido**) y culpa a Madrid, que «camina a pie de plomo». En noviembre las provincias se pierden y la corte está «en letargo».

## Cómo es la clave (de Cyphersolver)

Sílabas escritas que valen otras sílabas (*sa* = ma, *te* = en, *em* = se, *on* = co), números de una y dos cifras por sílabas (3 = n, 46 = de, 60 = la), números y grupos de palabra (167 = servicio, 171 = S.M., *man* = razón, *bur* = bien, 208 = aunque), z = que, N repite el grupo anterior y unos signos de vocal tras un grupo de palabra. La clave es de los agentes de Daniel Bourdeau, con testigos de Andrew Beling y la pista de Brice Dudout: [targets/monterrey1675](https://github.com/dbourdeau/cyphersolver/tree/main/targets/monterrey1675).

## Cómo se hizo

1. Protocolo escrito antes de copiar ([protocolo](resultados/protocolo.md)).
2. Cifra copiada a mano por la forma de cada signo y guardada en git antes de leer la parte cifrada de la traducción ([copia](transcripcion/cifra_1118_antes.txt)); después, cuatro correcciones mirando otra vez la imagen ([correcciones](transcripcion/correcciones.md)).
3. Prueba: letras de la traducción que la clave reproduce en orden, frente a 200 claves barajadas ([programa](analisis/prueba.py)).
4. Lectura con la clave y la traducción, con cada diferencia.

La carta de Loeches se hizo primero y entera; la de Salamanca, después, con el mismo protocolo.

## Archivos

- `transcripcion/`: copias de la cifra y de la traducción, y correcciones.
- `analisis/`: programas (`python3 -I analisis/prueba.py . 1118 "le repito" "obligacion"` y `python3 -I analisis/prueba.py . 0406 "y al" "facilit"`) y valores nuevos. La clave v6 se usa desde una copia local que no va a git (ver procedencia).
- `resultados/`: protocolo, prueba, descifrados y lectura.
- Procedencia: [datos/PROCEDENCIA.md](datos/PROCEDENCIA.md). Las imágenes solo se vieron en el visor de la BNE (CC BY 4.0); no se descargó ninguna.

## Créditos y licencia

Copias, prueba y lectura: Carlos Ortega (coforfe) con Claude, 1 de enero de 2027. Clave v6: agentes de Daniel Bourdeau, Andrew Beling y Brice Dudout (Cyphersolver). Imágenes: Biblioteca Nacional de España. Texto y datos: CC BY 4.0. Código: licencia en [LICENSE](LICENSE).
