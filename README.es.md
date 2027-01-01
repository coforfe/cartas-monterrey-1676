# Cartas del conde de Monterrey al duque de Villahermosa, 1676: prueba apartada de la clave de 1675

*English: [README.md](README.md)*

*Forma parte de la serie [Cartas en clave, 1521-1841](https://github.com/coforfe/cartas-cifradas/blob/main/README.es.md).*

## Resultado

**Textos en clave estudiados: 2**, en el tomo 6 de las cartas a Villahermosa (BNE Mss/2413): Loeches, 18 de noviembre de 1676 (f. 252r-v), y Salamanca, 6 de abril de 1676 (f. 147r-v). Los dos están en la cifra de las cartas de Monterrey de 1675 que Cyphersolver ya tiene leída (carpeta `monterrey1675`), no en la cifra toda de números que esa carpeta da para las cartas posteriores.

**Loeches, 18 de noviembre de 1676: hecho.**
- **Comprobado.** La clave v6 de `monterrey1675`, sin cambiarla, descifra la carta y coincide con su traducción de la época (f. 248r) en **0,835** de las letras (0,826 en la copia anterior a leer la traducción). El mejor de 200 claves barajadas llega a 0,335. La regla, escrita antes: aprobar con 0,80 y por encima de todas las barajadas. **Aprobada** ([prueba](resultados/prueba_1118.md)).
- Aviso a Cyphersolver: [n.º 5971](https://github.com/dbourdeau/cyphersolver/issues/5971).
- La carpeta `monterrey1675` decía que no quedaba ninguna carta con traducción sin usar para una prueba así. Esta carta no se usó para hacer la clave.
- **Dos valores nuevos** para la clave, cada uno en un sitio ([tabla](analisis/valores_nuevos.tsv)): *bez* = continúa y *150* = noticia. 150 estaba en la lista de códigos sin valor de esa carpeta.
- La cifra dice en dos sitios algo distinto de la traducción de la época: «el mayor: la una por lo que interesa…», donde la traducción pone «el mayor mal», y «al servicio de V.E., sin embargo con la l[…]», que la traducción se salta. Detalle en la [lectura](resultados/lectura_1118.md).

**Salamanca, 6 de abril de 1676: en curso.** La cifra ocupa unas 54 líneas. Su traducción parece estar en el f. 144v (imagen 150, izquierda). Por azar se vieron unas diez líneas de esa página antes de copiar la cifra; queda dicho en el [protocolo](resultados/protocolo.md).

## La lectura de Loeches

> … y siendo muy recíproca la mía, le repito el justo desconsuelo con que le acompaño en el abandono que me dice se le continúa, que por dos razones llega a ser el mayor: la una por lo que interesa el servicio de Su Majestad en la pérdida que amenaza a esas desamparadas provincias, y la otra por ver no tan malogrados como imposibilitados los efectos del desvelo de V.E. por el letargo en que permanece nuestra corte, en la cual anda todo tan confuso y desordenado que no me atrevo a particularizarlo a V.E., si bien no dudo que llegará a su noticia co[n harto desconsuelo] cuanto en ella pasa; con que [ta]pando los oídos a todo lo que sobre estas materias se me dice, me recojo a la soledad de mi retiro, en que me acompaña el contento de quedar, aunque in[útil] al servicio de V.E., sin embargo con la l[…] [ta]n suyo como pide mi cariño y [obligación].

Entre corchetes, lo tapado por la encuadernación o por la marca de agua de la imagen, completado con la traducción o el sentido (**no verificado**).

Monterrey, apartado del gobierno y retirado en Loeches, escribe a Villahermosa, gobernador de los Países Bajos, que se queja de que Madrid le abandona: las provincias se pierden y la corte está en letargo.

## Cómo es la clave (de Cyphersolver)

Sílabas escritas que valen otras sílabas (*sa* = ma, *te* = en, *em* = se, *on* = co), números de una y dos cifras por sílabas (3 = n, 46 = de, 60 = la), números y grupos de palabra (167 = servicio, 171 = S.M., *man* = razón, *bur* = bien, 208 = aunque), z = que, N repite el grupo anterior y unos signos de vocal tras un grupo de palabra. La clave es de los agentes de Daniel Bourdeau, con testigos de Andrew Beling y la pista de Brice Dudout: [targets/monterrey1675](https://github.com/dbourdeau/cyphersolver/tree/main/targets/monterrey1675).

## Cómo se hizo

1. Protocolo escrito antes de copiar ([protocolo](resultados/protocolo.md)).
2. Cifra copiada a mano por la forma de cada signo y guardada en git antes de leer la parte cifrada de la traducción ([copia](transcripcion/cifra_1118_antes.txt)); después, cuatro correcciones mirando otra vez la imagen ([correcciones](transcripcion/correcciones.md)).
3. Prueba: letras de la traducción que la clave reproduce en orden, frente a 200 claves barajadas ([programa](analisis/prueba.py)).
4. Lectura con la clave y la traducción, con cada diferencia ([lectura](resultados/lectura_1118.md)).

## Archivos

- `transcripcion/`: copias de la cifra y de la traducción, y correcciones.
- `analisis/`: programas (`python3 -I analisis/prueba.py . 1118 "le repito" "obligacion"`) y valores nuevos. La clave v6 se usa desde una copia local que no va a git (ver procedencia).
- `resultados/`: protocolo, prueba, descifrados y lectura.
- Procedencia: [datos/PROCEDENCIA.md](datos/PROCEDENCIA.md). Las imágenes solo se vieron en el visor de la BNE (CC BY 4.0); no se descargó ninguna.

## Créditos y licencia

Copias, prueba y lectura: Carlos Ortega (coforfe) con Claude, 1 de enero de 2027. Clave v6: agentes de Daniel Bourdeau, Andrew Beling y Brice Dudout (Cyphersolver). Imágenes: Biblioteca Nacional de España. Texto y datos: CC BY 4.0. Código: licencia en [LICENSE](LICENSE).
