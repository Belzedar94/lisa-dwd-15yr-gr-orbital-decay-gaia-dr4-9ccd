VERDICT: ASTRA_NEEDS_FIX | Ley cuadrupolar GR (8 DWDs LISA): A · E1 · [PHYS] | ZTF J0722-1839 (dP/dt): A · E1 · [PHYS] | ZTF J0538+1953 (dP/dt y masa chirp): A · E1 · [PHYS] | ZTF J2029+1534 (dP/dt): A · E1 · [PHYS] | ZTF J1901+5309 (dP/dt): A · E1 · [PHYS] | ZTF J1749+0924 (dP/dt): B · E1 · [PHYS] | Estándar relojes BJD_TDB (DR4+PS1+ZTF): A · E2 · [INFRA] | Gaia22ayj (pre-estallido DR4): A · E2 · [OBJ] | ZTF J0643+0318 (control acretante): B · E1 · [NULL]

# Informe de arbitraje científico R1 · Frente 43 de Wave 8

**Decisión editorial — revisión mayor antes de P2.** Corte del 20 de diciembre de 2026. Expediente evaluado en [bundle_p2](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2/REPORT.md), con la [escala v1.0](../../DISCOVERY_CLASSIFICATION_SCALE.md). En todo el informe, $p=\dot P/(10^{-12}\,\mathrm{s\,s^{-1}})$, salvo indicación expresa. Un valor negativo representa acortamiento del período. Z, G y PS1 designan ZTF, Gaia DR4 y Pan-STARRS1.

**El resultado más sólido es la curvatura negativa, especialmente en J0722 y J0538.** El problema más grave es que una observación G de campo de visión promedia hasta nueve CCD y el ajuste sellado la trata como una exposición de 4,4 s. Reconstruí las medias publicadas con los tiempos y pesos individuales. Para J0538 el mejor ajuste pasa de $p=-9,526$ a **−8,605**, con masa chirp equivalente **0,362 M☉**. Los ocho mínimos de CMO favorecen esa región de la solución. El exceso sobre el modelo de masas baja de 2,44 a aproximadamente 1,39 desviaciones típicas en $|\dot P|$. La afirmación de anomalía resuelta no supera R1.

Hay otras dos correcciones que afectan al resultado principal. **J1901 sí tiene 84 tránsitos G** en el servicio oficial. Y parte de las masas usadas para probar el exponente de GR incorpora medidas previas del propio decaimiento. Se reproduce la pendiente anunciada, pero su interpretación como prueba independiente de la ley cuadrupolar carece de base suficiente. No hay motivo para retirar el programa de cronometraje.

## 1. Qué queda en pie

La primera línea puntúa las mediciones cuantitativas del expediente. Para infraestructura y Gaia22ayj se delimita expresamente la parte verificada. La clase mide el impacto de esa afirmación, el grado mide sus pruebas. Una mejora de relación señal/ruido por sí sola no convierte una efeméride en referencia comunitaria.

| Afirmación falsable de R1 | Dictamen | Prueba decisiva o límite |
|---|---|---|
| Ocho DWD permiten contrastar una pendiente común con masas independientes de la evolución orbital | A · E1 · [PHYS] | La pendiente es compatible. La dependencia de las masas, el tratamiento de los modos y la selección impiden declarar verificada la ley. Rehacer con masas externas y su covarianza. |
| J0722 tiene el decaimiento y la incertidumbre absolutos publicados | A · E1 · [PHYS] | El signo sobrevive sin PS1 y sin Gaia. El módulo cambia con la respuesta de G, el color y el ajuste CCD. Hay que medir la cobertura del intervalo incluyendo esas decisiones y la identidad del eclipse. |
| J0538 aporta una masa chirp precisa de 0,385 M☉ y reduce de forma estable el error por un factor 15,7 | A · E1 · [PHYS] | La integración real de Gaia y la prueba predictiva CMO contradicen la precisión. Ajustar los tiempos de alta cadencia y conservar ambos modos. |
| J2029 presenta un decaimiento único próximo a −2,925 | A · E1 · [PHYS] | Dos soluciones separadas por Δ ≈ 1,30. Medir un mínimo en una época que discrimine sus predicciones. |
| J1901 tiene un decaimiento próximo a −1,17 sostenido por el arco temprano | A · E1 · [PHYS] | La serie G omitida aporta apoyo. La curvatura sin PS1 es débil y hay dependencia cromática. Repetir con G y validar fuera de muestra. |
| J1749 presenta un candidato a decaimiento | B · E1 · [PHYS] | La discrepancia en la conjunción y el ruido por bloques limitan la inferencia. Recuperar la efeméride de alta velocidad con época, ciclo y covarianza. |
| Las convenciones TCB, TAI y UTC mejoran el ajuste y una implementación portátil aproxima a ERFA en la malla probada | A · E2 · [INFRA] | Reproducido con controles de escala equivocada y datos de referencia. Se excluyen una garantía universal en milisegundos, una corrección de los archivos y un nuevo patrón de tiempo. |
| Gaia22ayj extiende la detección del reloj óptico hacia el pasado y el ajuste conjunto favorece signo positivo | A · E2 · [OBJ] | Verificada la extensión respecto a ZTF. Quedan abiertas la continuidad de fase, la ley de frenado y la identificación física del reloj. |
| J0643 permite descartar una deriva instrumental y asignar a un disco el desfase temprano | B · E1 · [NULL] | Se reproduce la no detección condicional Z+G y se cuantifica su sensibilidad. La causa del desfase y la deriva cero siguen indeterminadas. |

Los cuatro nuevos candidatos tienen valor como efemérides o como restricciones. Para alcanzar S habría que demostrar un cambio de referencia compartida comparable al de la órbita extendida de 2026 BT17 o una calibración transferible con consecuencias demostradas como Stripe 82. Aquí se aplican convenciones existentes a una muestra dirigida. El signo negativo de J0722 tiene apoyo interno considerable aun manteniendo en E1 la cifra con su barra de error. Esta revisión y sus descargas siguen siendo una investigación interna. El orden de madurez es E1 < E2 < E3 < E4.

## 2. V0 — prioridad y controles publicados

### Cobertura de la búsqueda

- Consulté la rama principal de [SkyDex en el corte final](https://github.com/macrogrants/skydex/tree/e18f03fe12cb68719cd6a8b21990af722c6f8b1e/findings) y los [PR abiertos](https://github.com/macrogrants/skydex/pulls?q=is%3Apr+is%3Aopen). Pasó de `045adf5f` a `e18f03fe` durante R1. Volví a consultar las referencias. El último árbol tenía 23.210 archivos, 13.977 en `findings/code/`. Comparé los 47 PR abiertos con la base común, 348 rutas añadidas o modificadas contadas por PR, 145 en ese subárbol. Se mantuvieron los 47 identificadores de revisión de los PR. Revisé títulos, cuerpos, nombres, texto versionado, identificadores y texto extraíble de 13 PDF. La coincidencia relevante es [BM-03 de J1901](https://github.com/macrogrants/skydex/blob/e18f03fe12cb68719cd6a8b21990af722c6f8b1e/findings/code/ztf-three-ellipsoidal-compact-binaries/benchmarks.csv#L4), recuperación de período 40,602 min. No contiene una derivada. El suplemento conserva `headlist`. No atribuyo cobertura de texto incrustado en cada imagen ni de enlaces externos de cada PR.
- Usé [arXiv](https://export.arxiv.org/api/query?search_query=all%3A%22double%20white%20dwarf%22&max_results=20), fechas de envío 2019-01-01 a 2026-12-20, variantes de designación, signos Unicode, coordenadas y autores. Los metadatos exactos por J0722, J2029, J1901, J1749 y J0538 dieron 0, 0, 1, 0 y 1 entradas. Amplié a Gaia DR4 y objetos compactos (31, de ellas 21 con prefijo 2612), DWD y cronometraje o verificación (106), Burdge (48) y Munday, Pelisoli o Kupfer (147). Son consultas solapadas. Procesé 53 PDF completos seleccionados, incluidos controles metodológicos, publicaciones anteriores al intervalo y algún resultado irrelevante. Busqué en el texto integral y revisé las tablas y páginas pertinentes, incluidas las tablas 3, 5 y 7 de Burdge y la 3 de Antipin. El inventario, las huellas y las listas de metadatos están en el suplemento. El recuento de resúmenes infravalora claramente los precedentes.
- En [Zenodo](https://zenodo.org/search?q=%22J0538%2B1953%22) obtuve 0, 0, 0, 0 y 1 registros por esas designaciones. El último es un [censo de variables azules](https://zenodo.org/records/25110421). No encontré allí una derivada publicada de estos cuatro candidatos. Contrasté búsquedas por texto con [OpenAlex](https://openalex.org/) y con [NASA NTRS](https://ntrs.nasa.gov/search), que devolvió cero por las cinco cadenas exactas. **ADS queda incompleto.** La consulta pública [ADS/SciX](https://scixplorer.org/) perdió la búsqueda al redirigir o exigió verificación de usuario y la API de ADS exigía autenticación. La interfaz interactiva no estuvo disponible. NTRS tiene otra cobertura. El estado de ADS queda sin determinar.

### Resultado por sistema

| Sistema | Precedente más cercano verificado en texto completo | Dictamen de prioridad al corte |
|---|---|---|
| J0722−1839 | [Burdge et al. 2020, tablas 3–5](https://arxiv.org/pdf/2009.02567#page=11), [Munday et al.](https://arxiv.org/pdf/2308.00036) y [caracterización de J0526](https://arxiv.org/pdf/2307.00645) | Identidad, período, masas o comparación. Sin medida directa ni cota observacional de $\dot P$ localizada. |
| J2029+1534 | [Burdge et al.](https://arxiv.org/pdf/2009.02567#page=14), incluida la variante PTF de la tabla 7, [modelos de mareas](https://arxiv.org/pdf/2507.21821) | Sin detección ni límite observacional localizado. Las predicciones que parten de las masas no cuentan como cronometraje. |
| J1901+5309 | [Coughlin et al. 2020](https://arxiv.org/pdf/2004.00456), J190125.42+5309, [Burdge et al.](https://arxiv.org/pdf/2009.02567), [trabajo de 2026](https://arxiv.org/pdf/2603.01330) | El descubrimiento y la órbita ya eran conocidos. No encontré una derivada o cota observada. |
| J1749+0924 | [Burdge et al.](https://arxiv.org/pdf/2009.02567#page=11), [Munday, Pelisoli y colaboradores](https://arxiv.org/pdf/2308.00036), [inferencia conjunta simulada de diciembre](https://arxiv.org/pdf/2612.16870) | La simulación utiliza el sistema conocido. Sin derivada ni cota observacional localizada. |
| J0538+1953 | [Antipin et al. 2025, ec. 2 y tabla 3](https://arxiv.org/pdf/2511.01651#page=4), [estudio de terceros cuerpos de diciembre](https://arxiv.org/pdf/2612.28502) | **Medida anterior inequívoca.** El trabajo de diciembre usa tres mínimos primarios GTC y los ocho CMO, más de seis años. La cota de unos 26 s al 95 % a período exterior de dos años es de tiempo de viaje de la luz, no de $\dot P$ libre. No contar esos ocho mínimos dos veces. |

También comprobé los trabajos de Burdge sobre la [binaria de 8,8 min](https://arxiv.org/pdf/2010.03555) y la [acretante de 13,7 min de 2023](https://arxiv.org/pdf/2303.13573), [Kupfer y Korol et al. con Gaia DR3](https://arxiv.org/pdf/2302.12719), [sesgos de verificación](https://arxiv.org/pdf/2404.03046), [la búsqueda de periodicidades Gaia DR4 que incluye J0643](https://arxiv.org/pdf/2612.20959) y [BGEM J1853−1854](https://arxiv.org/pdf/2612.27753). Identifico artículos por su identificador porque el sufijo anual a/b de Burdge cambia entre bibliografías. Distinguí detecciones de período, amplitudes LISA previstas, límites de terceros cuerpos y cronometraje secular. **V0 es provisional para las cuatro propuestas.** La redacción defendible es «no encontramos una medida anterior en el conjunto consultado». No certifico los ordinales de novedad mundial.

### Valores primarios y calibración

| Referencia | $p$ publicado | $p$ en P2 | Lectura |
|---|---:|---:|---|
| [J1539, Burdge et al. 2019, tabla 1 y sección 6.3](https://arxiv.org/pdf/1907.11291) | −23,73 ± 0,05 | −23,660 ± 0,023 | Diferencia +1,27σ con errores de P2. Las masas combinan varias restricciones, incluida la chirp inferida del decaimiento. |
| [J0651, Hermes et al. 2012](https://arxiv.org/pdf/1208.5051) | −9,8 ± 2,8 | −8,931 ± 0,305 | No pude atribuir −8,96 ± 0,14 a las dos fuentes citadas. Hermes obtiene 0,26 ± 0,04 y 0,50 ± 0,04 M☉. La pareja 0,247 y 0,49 está en la tabla comparativa de Burdge 2019. |
| [J0651, Brown, Parmar y Kilic, SPEC I, diciembre de 2026](https://arxiv.org/pdf/2612.25616) | −9,20 ± 0,15 espectroscópico, −9,20 ± 0,06 combinado | mismo ajuste | Respecto al combinado, +0,87σ formal con el error de P2. Corrige el control y conserva compatibilidad. |
| [PTF J0533, Burdge et al. 2019](https://arxiv.org/pdf/1910.11389) | −3,94 ± 0,80 | −3,556 ± 0,750 | La concordancia persiste. El error sellado termina en el borde y las masas incorporan la evolución orbital. |
| [Gaia22ayj, Rodríguez et al. 2025](https://arxiv.org/pdf/2501.01490) | +2,89 ± 0,12 | +2,656 ± 0,234 | La comparación formal da −0,89σ. Hay solapamiento de ZTF. Es un reloj óptico de una acretante magnética. |
| [J0538, Antipin et al.](https://arxiv.org/pdf/2511.01651#page=4) | −11,6 ± 2,2 | −9,526 ± 0,141 | La diferencia en $p$ vale +0,94σ. La comparación de masas 0,434 ± 0,050 frente a 0,385 ± 0,003 da unos 0,98σ. |

El criterio automático de calibración permite $|z|\le2$ **o** diferencia relativa ≤1 %. Una fila con una cita incorrecta puede pasar. El control de signos es útil, pero «4/4» no equivale a cuatro réplicas independientes ni prueba la cobertura del estimador.


## 3. Procedencia, selección y relojes

### Cotejo de filas públicas

Volví a descargar los diez campos desde los servicios públicos. [ESA DataLink](https://gea.esac.esa.int/data-server/data) con `RELEASE=Gaia DR4`, `ID=Gaia DR4 <source_id>`, `FORMAT=CSV` y `DATA_STRUCTURE=DATAMODEL_GAIA`, tanto `EPOCH_PHOTOMETRY` como `EPOCH_PHOTOMETRY_CCD`. Verifiqué además por [TAP de ESA](https://gea.esac.esa.int/tap-server/tap) los 16 campos de `gaiadr4.gaia_source` por objeto, incluida la corrección provisional de paralaje. En [IRSA](https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves) empleé `POS=CIRCLE ra dec 0.00055555556` y salida CSV. Es la consulta corriente con cobertura compatible con DR24, última MJD 60969,52 en la muestra. El servicio no permitió congelar la edición con el parámetro RELEASE. En [MAST DR2](https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection/metadata) pedí `detection.csv` en el mismo cono de 2″, hasta 5.000 filas.

Comparé por multiconjunto de filas, con multiplicidad, nombres de campos homólogos, identificadores enteros sin redondear, números convertidos y cadenas. Todas las columnas selladas entraron en la prueba, 24 en ZTF, 23 en G y 9 o 58 en PS1. Cada pareja indica **filas del CSV sellado / filas recuperadas**. La última columna contiene los recuentos que sobreviven a los cortes P2.

| Fuente | Z | G | PS1 | Usadas Z / G / PS1 | Años de P2 |
|---|---:|---:|---:|---:|---:|
| J0722 | 678 / 762 | 102 / 102 | 60 / 60 | 678 / 102 / 29 | 14,74 |
| J2029 | 1056 / 1134 | 44 / 44 | 24 / 24 | 1039 / 44 / 20 | 16,21 |
| J1749 | 2051 / 2098 | 52 / 52 | 51 / 51 | 2025 / 52 / 43 | 15,38 |
| J1901 | 4872 / 5138 | **ausente / 84** | 68 / 70 | 4534 / 0 / 39 | 15,34 |
| J0538 | 675 / 803 | 66 / 66 | 39 / 40 | 673 / 66 / 18 | 15,83 |
| J1539 | 1578 / 1652 | 58 / 58 | 44 / 44 | 1570 / 58 / 35 | 14,44 |
| J0651 | 1263 / 1475 | 60 / 60 | ausente / 73 | 1262 / 60 / 0 | 11,10 |
| J0533 | 884 / 966 | 56 / 56 | 80 / 80 | 884 / 56 / 53 | 14,90 |
| Gaia22ayj | 359 / 394 | 95 / 95 | ausente / 62 | 359 / 95 / 0 | 10,38 |
| J0643 | 973 / 1094 | 82 / 82 | 72 / 72 | 972 / 82 / 36 | 14,79 |

**Resultado — 15.442 de 15.442 filas selladas recuperadas**, en 27 CSV frente a 16.791 filas en los 30 conjuntos públicos. Cero discrepancias astrométricas entre los valores tabulados y TAP. El emparejamiento posterior reproduce los flujos normalizados y sus errores a menos de $3\times10^{-17}$ en las diez fuentes. La igualdad numérica de las filas incluidas no acredita exhaustividad ni identidad binaria entre exportaciones de archivos distintos.

En Z conservé `catflags=0`, error en magnitud positivo e inferior a 0,5, tiempo de exposición positivo, normalización por banda y techo de flujo relativo 1,5 o 2,5 para Gaia22ayj. La consulta amplia añade filas marcadas y banda i. Se distinguen los filtros de descarga de los de ajuste. En PS1 se exigen filtros 1–3, `psfQfPerfect>0,85`, flujo y error positivos y cociente inferior a 0,45. Los extras en J1901 y J0538 pertenecen a otros `objID`. La selección por flujo puede perder mínimos profundos. Para el análisis definitivo hay que publicar el conjunto inicial de fuentes y no detecciones, el criterio de cada exclusión, las asociaciones y el efecto de truncar los eclipses.

**J1901.** La [consulta G para 2134541781964072320](https://gea.esac.esa.int/data-server/data?RETRIEVAL_TYPE=EPOCH_PHOTOMETRY&ID=Gaia%20DR4%202134541781964072320&FORMAT=CSV&DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia%20DR4) da 84 medidas con flujo y error positivos entre BJD 2456965,88245 y 2458854,48120. Hay 62, 18, 1, 1 y 2 tránsitos con 9, 8, 7, 6 y 3 CCD. A efemérides Z+PS1 congeladas, perfilando únicamente los coeficientes fotométricos de G, estos datos dan $\chi^2_{\rm lin}-\chi^2_{\rm cuad}=+5,76$. Con la receta de 4,4 s y los tres archivos obtengo $p=-1,210_{-0,150}^{+0,145}$, raíz del contraste 9,30. Con Z+G sale −1,027 ± 0,342 y 2,97. La ausencia es del paquete. Se desconoce la causa de la omisión original.

**Otros datos excluidos.** PS1 aporta 50 detecciones tras cortes en J0651, con ajuste exploratorio −9,033 (−0,142/+0,133), y 33 en Gaia22ayj, `objID=80951263605706214`, separación mediana 0,044″, BJD 2455197,01885–2457009,06718. Al añadirlas a la segunda fuente obtengo +2,904 (−0,269/+0,211), $\chi_\nu^2=20,96$. Estas ampliaciones requieren revisar asociaciones, colores y confusión antes de incorporarlas al análisis principal.

### Conversión independiente a BJD en TDB

1. [IRSA, notas de DR24, sección 15](https://irsa.ipac.caltech.edu/data/ZTF/docs/releases/dr24/ztf_release_notes_dr24.pdf#page=12). `mjd` es inicio UTC. Sumé la mitad de `exptime` como intervalo físico. No se debe repetir el desplazamiento sobre una columna heliocéntrica ya centrada.
2. [Esquema de MAST](https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection/metadata) y [FAQ oficial PS1, apartado sobre tiempos](https://outerspace.stsci.edu/spaces/PANSTARRS/pages/298812205/PS1%2BFAQ%2B-%2BFrequently%2Basked%2Bquestions). La descripción de `obsTime` da el centro. La FAQ identifica explícitamente TAI y distingue la cabecera de la imagen. Se toma MJD TAI central, sin añadir media exposición. Los segundos intercalares importan, típicamente 34–35 s en esta muestra.
3. [ESA, campo `g_obs_time`](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry.html). Ya está baricentrado. Apliqué `Time(2455197.5, g_obs_time, format="jd", scale="tcb").tdb`. La transformación lineal de P2 es correcta, $t_{\rm TDB}=t_{\rm TCB}-1,550519768\,10^{-8}(t_{\rm TCB}-2443144,5003725)-65,5\,10^{-6}/86400$ en días. Diferencia máxima de 0,0403 ms al guardar un JD en doble precisión.

En tierra usé Astropy 8.0.3, escala de origen correcta, `EarthLocation` para Palomar (−116,863°, +33,356°, 1706 m) y Haleakalā (−156,256°, +20,707°, 3055 m), dirección ICRS fija cotejada con Gaia, efeméride de ERFA incorporada y `t.tdb + t.light_travel_time(sc, kind="barycentric", ephemeris="builtin")`. Es la referencia numérica solicitada con posiciones y tablas IERS locales. Una exactitud absoluta de observatorio también requeriría coordenadas y retardos instrumentales medidos. Este ensayo no usa DE440.

| Contraste, χ² bruto de convención equivocada menos correcta | P2 | R1 |
|---|---:|---:|
| G sin conversión, efemérides fijas J0722, J0643, J0651, J0538 y J1539 | 254,02 + 157,33 + 81,19 + 41,80 + 6,25 | 254,016 + 157,333 + 81,193 + 41,797 + 6,247 |
| Suma con época de referencia redondeada como en JSON | 540,59 | 540,59 al redondear cada término |
| Misma suma conservando la época completa | — | 542,24 |
| J0722, omitir TCB y reajustar todo | 68,85 | 68,87, $p=-3,446$ |
| J0722, PS1 como UTC y reajuste | 45,27 | 45,23, $p=-1,956$ |
| J0722, PS1 como inicio TAI y reajuste | 28,42 | 28,39, $p=-2,295$ |
| J1539, PS1 como UTC y reajuste | 29,02 | 27,10, $p=-23,411$ |

La última diferencia persiste con el optimizador continuo. Ambos ajustes prefieren el centro en TAI. El contraste fijo usa parámetros estimados con las mismas observaciones, por lo que 540,59 no equivale a una significación independiente. Al repetir el ensayo de malla de 1.000 MJD por dirección y sede, el peor RMS fue 26,3744 ms y el máximo absoluto 74,9141 ms. **MJD 55000–61000 cubre 18-06-2009 a 21-11-2025**. En las fechas reales el peor RMS sube a 32,36 ms en J0538 ZTF. Sustituyendo solo los tiempos en el mismo optimizador, $|\delta\dot P|$ alcanza $1,85\times10^{-15}$ en J0538, $1,92\times10^{-15}$ en J0651 y $3,18\times10^{-15}$ en J0643. Son pequeños frente a los errores de ajuste, pero refutan la garantía universal de menos de $3\times10^{-16}$ del informe.

### Respuesta de Gaia y calidad de tránsito

En [el modelo de datos FoV](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry.html) se describe una **media ponderada a lo largo de unos 44 s**. El [producto individual por CCD](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry_ccd.html) permite medir la ventana real. Emparejé por `transit_id`. Para las ocho curvas de eclipses de la tabla siguiente comprobé que el número de CCD disponibles coincidía con `g_n_obs` en cada tránsito. Con $w_j\propto1/\sigma_{j,\rm AF}^2$ normalizados, la discrepancia máxima entre $\sum_j w_j F_j$ y el flujo G publicado fue inferior a $9,7\times10^{-8}$ en valor relativo. En el modelo calculé $\sum_j w_j\,\overline{F_{\rm modelo}}(t_j,4,4\,{\rm s})$ usando cada instante AF en TDB y un único residual por tránsito. Esta prueba, `af.py`, conserva la cadencia y evita multiplicar artificialmente el número de datos independientes.

Añadí en cuadratura los [términos Gfov y Gccd de ESA](https://www.cosmos.esa.int/web/gaia/dr4-coefficients-for-photometric-error-renormalization), interpolados en magnitud con los extremos constantes y el suelo relativo de 0,015 de P2. Crédito a ESA/Gaia/DPAC/CU5, Saad Ahmed y Dafydd Wyn Evans. Los errores Gfov ya dependen de la dispersión dentro del tránsito. El peso de un eclipse rápido puede depender de su pendiente. La columna AF→G usa esos errores por tránsito y pesos de combinación originales. La columna CCD ajusta en su lugar las medidas individuales con Gccd, como prueba de sensibilidad que ignora covarianza entre CCD. La columna limpia usa el promedio rectangular de 43,3 s y solo tránsitos con ≥8 CCD y ninguna bandera AF.

| Fuente | N G / N con <8 / N con alguna marca / N limpios | $p$ AF→G y error local | $p$ CCD | $p$ limpio |
|---|---:|---:|---:|---:|
| J0722 | 102 / 2 / 41 / 61 | −2,917 (−0,203/+0,202) | −2,515 | −2,907 |
| J2029 | 44 / 1 / 18 / 26 | −2,899 (−0,153/+0,150) | −2,961 | −2,912 |
| J1749 | 52 / 1 / 13 / 39 | −2,383 (−0,322/+0,332) | −2,357 | −2,391 |
| J1901, incluyendo G | 84 / 4 / 31 / 52 | −1,203 (−0,150/+0,144) | −1,275 | −1,177 |
| J0538 | 66 / 2 / 24 / 42 | −8,605 (−0,249/+0,164) | −8,469 | −8,726 |
| J1539 | 58 / 3 / 25 / 33 | −23,669 (−0,028/+0,028) | −23,706 | −23,666 |
| J0651 | 60 / 3 / 24 / 36 | −8,732 (−0,413/+0,324) | −8,987 | −8,762 |
| J0643 con PS1 | 82 / 1 / 18 / 64 | −2,662 (−0,345/+0,345) | −2,523 | −2,639 |
| J0533 | 56 / 1 / 19 / 37 | Fourier de cuatro armónicos, −4,073 con errores Gfov | −3,549 | −3,983 |
| Gaia22ayj | 95 / 2 / 34 / 61 | Fourier de cuatro armónicos, +2,715 con errores Gfov | +2,912 | +2,180 |

En las dos últimas filas no se ha aplicado el ajuste AF→G de eclipses. El modelo Fourier libre absorbe una convolución común a través de sus coeficientes. Una media uniforme de nueve CCD separados 4,85 s ya lleva J0538 a −8,765. Cambiar únicamente los errores da −9,546. El efecto dominante procede de la integración. La anchura total primaria bloqueada para J0538 es 49,86 s, con fondo plano de 42,28 s. Un ingreso de 3,79 s queda muy mal representado por la exposición elegida en P2.

Leí `phot_ccd_proc_flags` en AF1–AF9, índices 1 a 9 después de SM. Los bits 6 y 7 afectan a la acumulación de la media por fuente y el bit 7 no elimina el CCD del promedio FoV. Un corte ciego puede censurar el eclipse real. En J2029 el corte estricto reduce la raíz del contraste a 2,44. Revisé [problemas conocidos](https://www.cosmos.esa.int/web/gaia/dr4-known-issues) y la [alerta de mayo de 2015](https://zenodo.org/records/24817700). Decodifiqué fila y tiempo OBMT del identificador de tránsito, comprobé filas 3 y 6 y apliqué también la ventana conservadora completa 2227,8–2242,7 revoluciones a todas las filas. **Ninguna de las diez fuentes tiene un tránsito en esa ventana**. Dos tránsitos de J1901 en mayo tienen OBMT 2253,80 y 2254,10. No se justifica retirar el mes entero.


## 4. Cronometraje independiente, ciclos y sensibilidad

### Qué se ajustó

Reescribí el cálculo del modelo integrado y la minimización en C++ y Python. La referencia de R1 usa las filas de P2 reconstruidas desde las descargas, tiempos ERFA y la misma aproximación G de 4,4 s para poder aislar la discrepancia. **Es una reestimación condicional.** Para la comparación controlada mantuve períodos de catálogo, recortes y geometría inicial obtenida al volver a bloquear la plantilla ZTF de la copia. Usé la efeméride sellada como origen de coordenadas y una semilla, además de arranques alternativos. No hice una nueva selección ciega de binarias. Los ensayos AF→G, anchos libres, armónicos y tiempos externos contrastan esa dependencia.

Con $\tau$ en segundos desde la mediana ZTF, $T$ separación de esa mediana respecto de la mediana PS1, o G para Gaia22ayj, y $P$ de catálogo, la fase en ciclos es

$$
\phi(\tau)=\phi_Z+f_Z\tau+\frac{u\tau}{PT}
-\frac{10^{-12}p}{2}\left(\frac{\tau}{P}\right)^2-\frac{h}{P}.
$$

Así, $\delta f_0=u/(PT)$, $\dot f=-10^{-12}p/P^2$ y $h$ es un retardo en segundos. En cada punto resolví por mínimos cuadrados ponderados una constante, dos trapecios integrados analíticamente a fases 0 y 0,5, cosenos fundamental y segundo, y seno fundamental con atenuación sinc. Cada serie tiene sus propios coeficientes. El ajuste base comparte una serie PS1 tras normalizar cada filtro. Para Gaia22ayj utilicé cuatro armónicos con coeficientes por serie, por lo que la fase constante relativa es libre. Para J0533 contrasté tres y cuatro armónicos.

Defino $\Delta=(\chi^2-\chi^2_{\min})/s$ con $s=\max(1,\chi^2_{\min}/\nu)$. Para el modelo condicionado $\nu=N-Kn_{\rm series}-3$ en eclipses y en Fourier se descuentan dos parámetros no lineales. P2 descuenta seis en eclipses. Los cruces locales de $\Delta=1$ se obtuvieron por optimización continua de los demás parámetros y búsqueda de raíz. El factor común es una aproximación de dispersión. Los errores estimados de cada archivo, las covarianzas del modelo y las colas de la prueba no se reducen a un único factor. **$\sqrt{\Delta_0}$ se da para reproducir la comparación del autor. No es una significación gaussiana global.**

| Fuente | $p$ P2 | $p$ R1, errores locales −/+ | $s$ | $\Delta_0$ | $\sqrt{\Delta_0}$ |
|---|---:|---:|---:|---:|---:|
| J0722 | −3,073 | −3,076 (0,210/0,210) | 1,604 | 126,19 | 11,23 |
| J2029 | −2,925 | −2,917 (0,156/0,154) | 1,322 | 25,79 | 5,08 |
| J1749 | −2,389 | −2,379 (0,331/0,330) | 1,100 | 15,72 | 3,96 |
| J1901, sin G | −1,167 | −1,177 (0,149/0,143) | 1,641 | 81,81 | 9,05 |
| J0538 | −9,526 | −9,546 (0,135/0,175) | 1,837 | 324,72 | 18,02 |
| Gaia22ayj | +2,656 | +2,665 (0,248/0,253) | 19,373 | 89,58 | 9,46 |
| J0643, tres archivos | −2,649 | −2,650 (0,347/0,348) | 2,430 | 55,59 | 7,46 |
| J0643, Z+G | +0,158 | +0,196 (0,651/0,653) | 2,216 | 0,090 | 0,30 |

En los controles recuperé J1539 −23,663 (0,028/0,028), J0651 −8,950 (0,336/0,306) y J0533 −3,569 con tres armónicos. Para J0533 encuentro $\Delta=0,417$ y 0,444 en los dos límites publicados, con cruces efectivos −4,710 y −2,421. Cuatro armónicos dan −4,084 (1,090/1,162). **La banda de ±0,750 de J0533 es el tamaño de la ventana explorada.** En `reproduce_all.py`, líneas 530–601, el intervalo conserva el último nodo interior de 33 puntos sin interpolar ni ampliar los límites. El paso típico 0,046875 explica múltiplos como 0,140625 y 0,1875. El error pequeño de J1901 y las cifras de precisión de J0538 deben recalcularse. El código asigna 999 si la malla no devuelve otro valle. No es una distancia de verosimilitud medida.

### Perfiles y alias de ciclo

Para cada uno de los siete sistemas solicitados evalué un mapa de 201×201 puntos en $a=u/P$ y $b=(p-p_\ast)/B$, $B=2\,10^{12}(P/T)^2$. El rango de **cada coordenada** es de −10 a +10 ciclos, paso 0,1. El desplazamiento acumulado hacia la mediana temprana, relativo a la referencia y salvo fase constante, es $-(a+b)$. Perfilé los parámetros lineales en cada punto y muestreé diez fases iniciales en eclipses. Refiné de forma continua hasta 100 mínimos de malla y 123 semillas adicionales a intervalos de medio ciclo, con desplazamientos en frecuencia. Conservo además superficies locales 51×51 con fase refinada numéricamente, y un perfil 1D multiorigen de 151 valores más los puntos de interés y el cero. La envolvente amplia discreta 1D se obtiene minimizando las columnas del mapa para cada $b$. Los perfiles 1D densos cubren los intervalos publicados de cada sistema, desde [−5,5, +1,5] para J0722/J2029/J1749 hasta [−13, +2] para J0538.

| Sistema | $T$ (años) | $B$ | Menor Δ hallada lejos del conteo central | Rival local de interés |
|---|---:|---:|---:|---|
| J0722 | 8,73 | 53,34 | 686,6 | Sin competidor próximo en la exploración, persiste simetría de media órbita |
| J2029 | 9,30 | 36,38 | 265,4 | −3,8534 con Δ 1,305 |
| J1749 | 8,12 | 76,62 | 137,3 | −0,7487 con Δ 9,42 |
| J1901 | 8,77 | 154,83 | 7757,7 | Sin competidor próximo identificado |
| J0538 | 10,54 | 13,57 | 308,1 | −8,5305 con Δ 3,158 |
| Gaia22ayj | 3,84 | 42,94 | 397,6 | Sin rival próximo dentro del modelo estacionario |
| J0643 | 7,95 | 155,75 | 8086,9 | La discrepancia entre archivos domina |

«Lejos» significa $|a+b|>0,25$ entre mínimos refinados. Es un diagnóstico de la búsqueda, no una cota matemática inferior sobre todo el plano. El mapa amplio usa fase discreta antes del refinamiento y un rango finito de semillas. No certifico un óptimo global exacto entre nodos ni la unicidad bajo cualquier perfil de eclipse. Las superficies locales y el fichero `bestN.txt` son los adecuados para intervalos internos. Los números lejanos no deben convertirse en probabilidades. La exploración amplia es diagnóstica, algunos valores de $p$ son físicamente extremos. En el código sellado los índices −4…4 y −5…5 con espaciado 0,25 sobre el arco completo inicializan ±1 y ±1,25 ciclos, respectivamente, antes de Powell. El comentario sobre cinco ciclos confunde índice con ciclo.

- **J2029.** La separación de los dos modos corresponde a unas 0,034 vueltas, no a una órbita perdida. El peso relativo de los máximos bajo la escala adoptada es $\exp(-1,305/2)\simeq0,52$, sin incorporar volumen ni prior. En Z+G el mejor valor es −2,333. Fijar −2,917 cuesta 1,17 y fijar −3,853 cuesta 5,09. El segundo modo está menos favorecido aunque sigue siendo imprescindible declarar la ambigüedad.
- **J1901.** ZTF abarca BJD 2458197,93–2460969,72. Por sí solo mide $p=-0,718\pm0,361$. Al propagar la covarianza local conjunta de fase, frecuencia y curvatura hasta la mediana PS1 obtengo **10,70 s, 0,00439 ciclos**. Hasta la primera detección útil son 13,12 s, 0,00538 ciclos. El desplazamiento central en la mediana respecto a la solución completa es −9,49 s. La conexión de ciclos es excelente condicionada a la plantilla aunque ZTF aislado apenas discrimina la curvatura. La precisión procede del arco PS1, con detecciones útiles ya en 2010. El control de G refuerza el signo.
- **J0538.** El segundo mínimo está a unas 0,091 vueltas. Supera la prueba de plausibilidad por datos externos de la sección 6. El 4,76 de P2 sobrestima la separación y cruza indebidamente la frontera de clasificación de 4.

### Omisión de puntos, años e instalaciones

Reajusté el modelo alternativo y el nulo local al retirar por turno **10.906 observaciones** de las siete series principales. Repetí retirando todos los puntos de cada año aproximado de 365,25 días y cada archivo completo. Se conservan las normalizaciones y la plantilla previamente establecidas. El mínimo Δ y la amplitud del cambio de $p$ pueden corresponder a observaciones distintas. Los valores individuales están en `jackN.txt`. Las columnas de instalaciones muestran $p$ seguido de $\sqrt{\Delta_0}$ entre paréntesis.

| Sistema | Rango al omitir un punto | Mín. Δ y archivo | Rango al omitir un año | Z solo | Sin G | Sin PS1 | Sin Z |
|---|---|---|---|---|---|---|---|
| J0722 | −3,288 a −2,974 | 107,21 PS1 | −3,479 a −2,965 | −3,025 (3,20) | −2,949 (9,11) | −3,437 (9,47) | −1,486 (2,32) |
| J2029 | −3,841 a −2,147 | 18,55 G | −4,140 a −2,750 | −1,689 (1,88) | −2,913 (2,38) | −2,333 (4,63) | −5,109 (3,62) |
| J1749 | −2,481 a −2,253 | 9,75 G | −2,506 a −2,297 | −2,804 (2,47) | −2,376 (3,13) | −2,720 (3,45) | +0,400 (0,10) |
| J1901 | −1,229 a −1,031 | 54,94 PS1 | −1,268 a −0,990 | −0,718 (1,99) | serie completa | Z solo | PS1 sin restricción útil |
| J0538 | −9,623 a −8,727 | 253,36 PS1 | −9,836 a −8,517 | −8,912 (13,17) | −8,582 (15,81) | −9,614 (15,83) | −8,840 (14,08) |
| Gaia22ayj | +2,341 a +2,933 | 74,96 G | +2,239 a +3,300 | +3,779 (10,74) | Z solo | serie completa | +8,605 (2,37) |
| J0643 | −2,759 a −2,141 | 30,80 PS1 | −3,090 a −1,654 | +0,238 (0,16) | −2,601 (7,29) | +0,196 (0,30) | −12,050 (6,09) |

Los ajustes reducidos se dejaron salir de los límites iniciales para diagnosticar falta de identificación. En J1901, PS1 aislado llega a +46,3 con Δ 3,11. El valor fuera del rango es diagnóstico. **J0538 cambia de mínimo** al retirar el tránsito G en BJD 2457971,457765. Omitir 2015 da −8,517. Al omitir solo temporadas ZTF queda −9,554 a −9,502. La frase de `RED_TEAM_AUDIT.md` sobre la supervivencia de todos los jackknives no se sostiene. En J2029 son influyentes las filas PS1 2455029,045257 y 2456487,052596. En J1901 omitir 2455737,038415 deja Δ 54,94. En J0722 la menor Δ aparece al quitar PS1 2456664,923578. En J1749 la misma prueba señala G 2457100,680233. Influencia no implica contaminación. Harían falta imágenes u otros diagnósticos para descartar físicamente un punto.

### Color, anchura, asimetrías y exposición

Sustituí la banda PS1 común por coeficientes independientes g/r/i, añadí un seno al doble de la frecuencia para asimetría y varié anchuras de ambos eclipses y escalas por serie entre 0,7 y 1,3. La columna de anchuras usa G de 43,3 s con errores ampliados y, para J1901, incluye G. Las dos primeras columnas conservan G y PS1 del paquete y alternan el color de ZTF.

| Fuente | Zg | Zr | PS1 desglosado | Seno adicional | Anchuras libres |
|---|---:|---:|---:|---:|---:|
| J0722 | −2,825 | −3,269 | −3,458 | −3,075 | −2,790 |
| J2029 | −3,904 | −4,044 | −3,500 | −2,939 | −2,926 |
| J1749 | −2,454 | −2,536 | −2,430 | −2,391 | −2,018 |
| J1901 | −1,100 | −1,368 | −0,856 | −1,170 | −1,303 |
| J0538 | −9,490 | −8,669 | −9,621 | −9,632 | −8,872 |
| J0643 | −3,298 | −2,964 | −2,639 | −3,480 | −2,780 |

Añadir Zi donde quedan al menos 20 puntos aporta 33 en J2029, 253 en J1901 y 31 en J0643. Resultan −2,915, −1,176 y −2,703, respectivamente. J0722 tiene 16 Zi sin marcas antes del corte de tamaño de muestra por banda. No hay serie Zi útil comparable para J0538 o J1749. En PS1, J0538 solo conserva 1/14/3 medidas g/r/i y J2029 4/7/9. Con seis coeficientes por banda varias soluciones son de rango deficiente. Se usó regularización diagonal numérica de $10^{-9}$. Estos ajustes y las anchuras que alcanzan límites diagnostican sensibilidad, sin establecer una nueva efeméride.

Con los demás parámetros fijos, los retardos de J0538 en Zg y Zr son +3,66 y −1,88 s, con mejoras brutas 17,66 y 7,22. En J0722 son −0,79 y +0,05 s, mejoras 0,20 y prácticamente cero. El seno fundamental ya admite beaming. El segundo seno y las diferencias cromáticas prueban grados de libertad adicionales, sin identificar por sí solos un efecto O'Connell o beaming. Un Fourier libre de cuatro armónicos da −10,96 para J0538 y −3,98 para J0722. Su escasa resolución del ingreso limita esa comparación. Hace falta un modelo común de geometría con brillo superficial por banda, oscurecimiento de limbo, irradiación y retardos tratados conjuntamente.


## 5. Calibración del error y del nulo

El Monte Carlo del paquete (`reproduce_all.py`, líneas 662–801) conserva marcas temporales, máscaras, plantilla y sobredispersión, pero compara el estadístico de datos optimizados con Powell con el de simulaciones gaussianas independientes sobre **31 curvaturas, cinco frecuencias iniciales hasta ±0,44 ciclos y tres fases hasta ±0,008 ciclos**, sin repetir el bloqueo de la geometría ni la optimización continua del dato. En el dato son 37 curvaturas iniciales, nueve frecuencias, perfil fino de 33 puntos y nulo multiorigen. La simulación tampoco repite la selección de los sistemas. La frase «estrictamente emparejado» incumple el criterio P2 de la escala.

El cálculo binomial en sí es correcto. Para cero de 300, rango corregido $1/301=0,003322$ y cota superior unilateral exacta al 95 % $1-0,05^{1/300}=0,009936$. Para uno de 300, $2/301=0,006645$ y cota 0,015715. Son estadísticas de la prueba ejecutada, no probabilidades posteriores ni tasas globales de falsa alarma. La dispersión de las 100 inyecciones de J0538 en P2 es **0,450**, 3,2 veces el error 0,141, con valor inyectado −7,340 y mediana −7,500. La métrica de recuperación en dos errores usa además un suelo de 0,6. Detectar el signo en todas las inyecciones no valida intervalos de un error.

**R1.** Volví a aplicar el mismo estimador local a dato, nulos y señales sintéticos dentro del ensayo de R1. Para cada serie utilicé los residuos del ajuste alternativo. En 300 réplicas multipliqué por un signo aleatorio común dentro de cada bloque de 30 días y serie, conservando juntos residuos correlacionados. En otras 120 permuté los residuos divididos por su error dentro de cada serie y repuse el error de destino. Añadí cada realización tanto a la predicción nula como a la señal ajustada. Repetí el ajuste lineal y cuadrático, la escala y las semillas de ambos modelos. Las semillas pseudoaleatorias son $43300+10i+k$, índice de catálogo $i$ y método $k=0,1$. Para J0643 probé el nulo Z+G. Se conserva la geometría elegida, la búsqueda es local alrededor de las soluciones y las semillas incluyen información del dato. Es una sensibilidad condicional al muestreo y a la plantilla de referencia. No calibra la selección de los diez blancos, la búsqueda de ±10 ciclos ni el nuevo modelo AF→G.

| Sistema | Excesos en bloques / 300 | Percentil 95 de Δ bajo nulo | DE de $p$ al reinyectar señal, bloques / permutación | Intervalo central 68 % por bloques |
|---|---:|---:|---:|---:|
| J0722 | 0 | 3,41 | 0,209 / 0,209 | −3,300 a −2,867 |
| J2029 | 0 | 3,51 | 0,261 / 0,295 | −3,119 a −2,844 |
| J1749 | 0 | 5,90 | 0,706 / 0,592 | −2,965 a −1,699 |
| J1901 | 0 | 2,96 | 0,148 / 0,137 | −1,343 a −1,031 |
| J0538 | 0 | 5,97 | 0,179 / 0,220 | −9,651 a −9,393 |
| Gaia22ayj | 0 | 15,79 | 0,440 / 0,375 | +2,230 a +3,013 |
| J0643 Z+G | 234 | 3,90 | 0,665 / 0,743 | −0,565 a +0,798 |

En permutaciones hubo 0/120 en las seis primeras filas y 89/120 en el control. En J1749 el 0/300 de este ensayo y el 1/300 de P2 son compatibles con fluctuación de muestra y métodos distintos. La dispersión 0,706 y el 83,3 % de recuperaciones con Δ ≥9 al reinyectar la señal muestran una fragilidad que se pierde al citar «4σ». La forma asimétrica de las colas en J2029 hace poco descriptivo el error central. El percentil 95 de 15,79 para Gaia22ayj es especialmente incompatible con usar de manera automática la referencia 3,84 de un grado de libertad. El escalado común no blanquea la serie.

## 6. Pruebas que distinguen las interpretaciones

### Conjunciones externas y J1749

La [tabla 3 de Burdge et al.](https://arxiv.org/pdf/2009.02567#page=11) especifica época de conjunción superior en MBJD TDB. La [tabla 7](https://arxiv.org/pdf/2009.02567#page=29) documenta la instrumentación. Una época de referencia no equivale automáticamente a una exposición obtenida esa noche. Calculé el residuo como instante publicado menos instante predicho del mínimo más cercano, reduciendo la fase módulo 0,5 cuando corresponde. Los errores ilustrativos de R1 proceden de propagar la inversa de la curvatura local en frecuencia, derivada y fase. No incluyen ambigüedad de eclipse, correlaciones con las publicaciones ni variaciones de forma.

| DWD | $T_0$ publicado, BJD TDB − 2400000,5 | $P$ publicado (s) | Fotómetro listado | Residuo P2 reproducido (s) | R1 condicionado ± error de predicción (s) | AF→G (s) |
|---|---|---|---|---:|---:|---:|
| J0722 | 58874,1823868(11) | 1422,548655(71) | ULTRACAM | +0,049 | +0,034 ± 1,460 | +1,135 |
| J2029 | 58757,255378(55) | 1252,056499(41) | CHIMERA | −0,799 | −0,727 ± 1,975 | −0,421 |
| J1749 | 58634,41086(2) | 1586,03389(44) | CHIMERA | −18,320 | −18,303 ± 1,782 | −18,397 |
| J1901 | 58703,3738042(31) | 2436,10817(93) | CHIMERA | +0,600 | +0,591 ± 0,388 | +0,615 |
| J0538 | 58734,23560684(49) | 866,60331(16) | HiPERCAM | −2,106, omitido en P2 | −2,178 ± 0,835 | −1,033 |

En J0722 se reproduce +0,05 s solo al permitir el eclipse opuesto, con diferencia de aproximadamente −711,225 s respecto al cero de la plantilla. Ese número no valida el cero absoluto a 50 ms. En J0538 se omitió un control de 0,0423 s de incertidumbre publicada. Su discrepancia local ronda 2,61σ con el error de predicción. El criterio del paquete selecciona únicamente J0722, J2029 y J1901 para su supuesto máximo externo de 0,80 s.

En J1749 se reproduce el desfase. Combinar ciegamente 1,728 s publicados y 1,782 s locales da 7,37σ nominales. **La época 58634,41086 corresponde al 31 de mayo de 2019**, mientras que la tabla 7 indica CHIMERA el 15 de julio de 2020. Al trasladar la efeméride lineal tabulada aproximadamente 22.367 ciclos hasta esa noche, el residuo pasa a −6,07 s y solo $N\sigma_P$ ya vale 9,84 s. Este ejercicio no sustituye al mínimo original ni conoce la covarianza $T_0,P$. Por tanto, ni procede absolver la discrepancia como ruido ni interpretar los 18,32 s como fallo probado del reloj de CHIMERA. Deben recuperarse los tiempos individuales y la definición de conjunción.

### J0538 — control predictivo con ocho mínimos CMO

Usé las ocho épocas y errores en días de la [tabla 3 de Antipin et al.](https://arxiv.org/pdf/2511.01651#page=4), en su orden publicado, ciclos −25327, −25227, −8553, −4569, 0, 3392, 27042 y 28144. Ningún tiempo CMO entró en la elección inicial de los mínimos del perfil de archivo. La tabla indica JD baricéntrico. Para concentrar el contraste en la evolución temporal permití un único desplazamiento aditivo, sin dar por conocida una sincronización absoluta a décimas de segundo. Los residuos previos a quitar esa constante son los siguientes.

| Serie de archivo | O−C en segundos, orden de la tabla CMO | χ² con desplazamiento libre, 7 grados nominales |
|---|---|---:|
| P2, −9,526 | −2,25 / −3,64 / +0,81 / +1,26 / +1,90 / +1,97 / +5,49 / +5,67 | **68,49** |
| R1, −9,546 | −2,20 / −3,59 / +0,90 / +1,36 / +2,01 / +2,09 / +5,67 / +5,85 | 71,28 |
| Otro modo de archivo, −8,530 | −2,41 / −3,80 / −0,78 / −0,71 / −0,52 / −0,79 / +0,05 / +0,09 | **3,82** |
| AF→G, −8,605 | −2,47 / −3,87 / −0,78 / −0,68 / −0,47 / −0,73 / +0,26 / +0,31 | **5,16** |
| CCD individuales, −8,469 | −2,53 / −3,93 / −1,02 / −0,98 / −0,83 / −1,13 / −0,49 / −0,47 | 2,37 |

La primera comparación mantiene fijos los parámetros de archivo. Al sumar a la covarianza de los tiempos CMO $J\,C_{\phi,f,\dot f}\,J^\mathsf{T}$ del modo local de referencia y perfilar el desplazamiento, la solución sellada da 24,81. Un suelo adicional de 1 s por tiempo reduce ese valor a 14,72. Un ajuste conjunto exploratorio del contraste de archivo de 4,4 s y el χ² de CMO da una solución en −8,455 con suma 5,50. Esto indica sensibilidad a forma, pesos y elección de modo. La selección posterior del rival impide tratar la diferencia entre filas como una detección nueva.

Como comprobación separada, ajusté solo los ocho mínimos a $T(E)=T_0+PE+QE^2$ por mínimos cuadrados con pesos inversos a las varianzas publicadas y $\dot P=2Q/P$. Resulta −9,146 ± 3,165. La ecuación 2 publicada comunica −11,6 ± 2,2. Sin reconstruir los pesos y covarianzas del artículo no atribuyo esa diferencia a un error de los autores. Una comparación escalar de dos derivadas puede ser compatible aunque falle la predicción de tiempos específicos.

**Conclusión cuantitativa.** La división $2,2/0,1406=15,65$ explica el 15,7× en el texto. El redondeo previo a 0,141 da 15,60×. Ninguna de las dos operaciones explica 12×. Usar la semianchura media del perfil AF→G, 0,206, daría unos 10,7× locales. Tampoco es un factor validado de precisión total. Retiraría el multiplicador hasta integrar los modos, los errores de plantilla y el control externo.

### Gaia22ayj y J0643

**Gaia22ayj.** El primer G utilizado es del 29-11-2014 y el primer ZTF del 06-11-2018. La extensión son 3,94 años respecto a ZTF. La primera detección antecede unos 7,26 años al episodio del 03-03-2022 y G termina en 2019. El ajuste Z+G abarca el estallido a través de ZTF. El Fourier de cuatro armónicos con coeficientes propios por banda admite desplazamientos constantes entre observatorios. No garantiza una conexión absoluta de cada pulso.

Dividí en la fecha del estallido documentado por [Rodríguez et al.](https://arxiv.org/pdf/2501.01490). Antes hay 347 puntos con $p=+1,916\pm0,55$ y Δ 10,86, después 107 con $+1,36\pm4,22$ y Δ 0,105. Permitir un salto de fase da −6,40 s, $p=+2,798$ y mejora escalada 0,55. Permitir salto y cambio de frecuencia da −4,77 s, deriva adicional +11,36 s/año, $p=+1,923$ y mejora 4,43 por dos parámetros. El rival con ambos saltos y curvatura nula empeora 7,21 frente al modelo suave. La dispersión y la breve sección posterior permiten evolución del pulso. Se sostiene la extensión con tendencia positiva. No se demuestra continuidad estricta del frenado ni se distingue rotación de batido con este ajuste.

**J0643.** Frente a la efeméride lineal Z+G, la fase común de PS1 se optimiza en −37,10 s, frente a −37,6 s por el método O−C de P2. La diferencia de χ² entre esos dos desplazamientos es solo 0,033. Con la solución cuadrática Z+G sale −39,55 s. La etiqueta «2012» resume 36 detecciones de más de una temporada. Al ajustar simultáneamente los tres archivos y un salto PS1, el ajuste lineal obtiene −33,13 s y χ² 2638,00. La solución cuadrática con salto da $p=-2,925$, salto +5,51 s y χ² 2582,46, apenas 0,81 mejor que la cuadrática sin salto. Un desplazamiento constante de PS1 no explica toda la estructura. [Stringer, Kupfer y Dorsch](https://arxiv.org/pdf/2303.05523) motivan una geometría de acreción. No establecen que ese disco causara este desfase.

Medí la potencia del control Z+G congelando la plantilla nula, desplazándola en las fechas reales, añadiendo residuos por bloques y reajustando ambos modelos en 150 ensayos por valor. Con Δ >9 y signo correcto, las recuperaciones para $p=-3,-2,-1,+1,+2,+3$ fueron **141, 83, 12, 15, 70 y 143 de 150**. A cero ningún ensayo superó el umbral. La detección es poco sensible a magnitudes 1–2. La distribución nula de $p$ por bloques tiene percentiles 2,5 y 97,5 de −1,15 a +1,29. No son un intervalo universal para la deriva instrumental. El control admite una no detección condicional en esta ventana y no identifica una causa única.


## 7. Interpretación física

### Masa chirp y contraste poblacional

Para una binaria circular, puntual, de masas constantes y sin torques adicionales, $E=-\mu(GM)^{2/3}(2\pi/P)^{2/3}/2$. Al imponer balance con la luminosidad cuadrupolar $\mathcal{L}=32G^4\mu^2 M^3/(5c^5a^5)$ y usar Kepler se obtiene

$$
\mathcal M=(M_1M_2)^{3/5}(M_1+M_2)^{-1/5},\qquad
\dot P_{\rm GR}=-\frac{96}{5}(2\pi)^{8/3}
\left(\frac{G\mathcal M}{c^3}\right)^{5/3} P^{-5/3}.
$$

El signo, la potencia de $2\pi$ y las dimensiones s/s del código son correctos. Usé $GM_\odot/c^3\simeq4,92549$ μs y períodos orbitales en segundos. La inversión de $|\dot P|$ produce una **masa chirp equivalente bajo GR**. Si intervienen mareas, aceleración o transferencia de masa, la inversión absorbe esas contribuciones. La detección es electromagnética. Tampoco se debe atribuir masa dinámica a la inversión formal de J0643.

Recalculé las masas de las [tablas 3 y 5 y sección 3 de Burdge et al.](https://arxiv.org/pdf/2009.02567#page=14). En las cinco candidatas faltan semiamplitudes dinámicas en esas filas de la tabla 3. La inferencia combina temperaturas, geometría de eclipses y relaciones masa–radio. Llamarlas «ocho masas espectroscópicas independientes» es incorrecto. Se usan a continuación las incertidumbres simetrizadas de `targets_catalog.json`. La propagación lineal con masas independientes usa $\partial\ln\mathcal M/\partial M_j=3/(5M_j)-1/[5(M_1+M_2)]$. Harían falta las posteriores conjuntas para una incertidumbre física completa.

| DWD | $M_1,M_2$ y errores adoptados (M☉) | $\mathcal M_{\rm modelo}$ | $-p_{\rm GR}$ | $\mathcal M_{\rm eq}$ P2 | $\mathcal M_{\rm eq}$ R1 AF→G o tres armónicos |
|---|---|---:|---:|---:|---:|
| J0722 | 0,38±0,04 y 0,33±0,03 | 0,30813 ± 0,02139 | 2,875 ± 0,333 | 0,32069 | 0,31080 |
| J2029 | 0,32±0,04 y 0,30±0,04 | 0,26970 ± 0,02466 | 2,849 ± 0,434 | 0,27404 | 0,27256 |
| J1749 | 0,40±0,06 y 0,28±0,045 | 0,29042 ± 0,03202 | 2,173 ± 0,399 | 0,30741 | 0,30695 |
| J1901 | 0,36±0,04 y 0,36±0,05 | 0,31340 ± 0,02787 | 1,207 ± 0,179 | 0,30715 | 0,31288 |
| J0538 | 0,45±0,05 y 0,32±0,03 | 0,32940 ± 0,02382 | 7,340 ± 0,885 | 0,38517 | 0,36238 |
| J1539 | 0,61±0,02 y 0,21±0,015 | 0,30323 ± 0,01270 | 21,832 ± 1,525 | 0,31821 | 0,31829 |
| J0651 | 0,247±0,015 y 0,49±0,02 | 0,29939 ± 0,01125 | 7,703 ± 0,482 | 0,32718 | 0,32280 |
| J0533 | 0,652±0,039 y 0,167±0,03 | 0,27512 ± 0,02857 | 3,017 ± 0,522 | 0,30362 | 0,30429 |

Para J0538, $(9,526-7,340)/\sqrt{0,1406^2+0,8847^2}=+2,44$. En la variable con signo $\dot P_{\rm obs}-\dot P_{\rm GR}$ es −2,44. En masa, $(0,38517-0,32940)/\sqrt{0,00341^2+0,02382^2}=+2,32$. En el cociente $\kappa=|\dot P|/|\dot P_{\rm GR}|-1$ resulta +0,298 ± 0,158. Son estadísticos distintos. AF→G da +1,39σ en módulo y 0,3624 M☉, error local aproximado 0,0052 M☉. La solución de archivo −8,530 equivale a 0,3605 M☉ y +1,33σ. Ninguna exige física adicional.

En J1539, [Burdge et al., sección 6.3](https://arxiv.org/pdf/1907.11291) incorporaron a las masas una restricción de chirp y consideraron las mareas. Estimaron $\dot P_{\rm tide}/\dot P_{\rm GW}\simeq0,067$ para su modelo. En [J0533](https://arxiv.org/pdf/1910.11389) también se combinan velocidades y chirp. Unas mediciones de tiempos diferentes pueden ser independientes estadísticamente sin que las masas usadas para probar el exponente sean independientes de la hipótesis GR.

Ajusté intercepto libre y pendiente en $x=\ln P$, $y=\ln|\dot P|-(5/3)\ln\mathcal M$. Para reproducir la hipótesis de independencia usé $s_y^2=(\sigma_p/p)^2+(5\sigma_{\mathcal M}/3\mathcal M)^2$ y pesos $s_y^{-2}$. La expresión de la varianza añade $-(10/3)\operatorname{Cov}(\ln|\dot P|,\ln\mathcal M)$ y covarianzas entre sistemas. La base del logaritmo no cambia la pendiente. Los errores siguientes son internos de la regresión sin reescalar por la dispersión residual.

| Prueba | N | $\alpha$ | Diferencia respecto a −5/3 en errores formales | χ² / grados de libertad |
|---|---:|---:|---:|---:|
| P2, masas redondeadas como JSON | 8 | −1,68624 ± 0,07765 | −0,25 | 3,00 / 6 |
| Masas sin redondear | 8 | −1,68628 ± 0,07763 | −0,25 | 3,00 / 6 |
| Sin error de masa | 8 | −1,52494 ± 0,01544 | +9,18 | 70,96 / 6 |
| Sin J1539, con error de masa | 7 | −1,83591 ± 0,13560 | −1,25 | 1,19 / 5 |
| Sin J1539, sin error de masa | 7 | −1,95519 ± 0,06265 | −4,61 | 20,75 / 5 |
| Sin J1539 ni J0533, con error de masa | 6 | −1,83933 ± 0,13625 | −1,27 | 1,13 / 4 |
| Solo J0722, J2029, J1749, J1901 y J0538 | 5 | −1,95381 ± 0,20074 | −1,43 | 0,52 / 3 |
| R1 AF→G y J0533 de tres armónicos, errores locales simetrizados | 8 | −1,69756 ± 0,08003 | −0,39 | 1,20 / 6 |
| Igual sin J1539 | 7 | −1,80157 ± 0,14366 | −0,94 | 0,44 / 5 |
| Igual, solo las cinco anteriores | 5 | −1,83133 ± 0,20946 | −0,79 | 0,33 / 3 |

**P2 sí propaga el error marginal de masa.** Quitar ese término crea una tensión espuria, muy sensible a J1539. J1539 y J0651 suman el 63,5 % del peso inverso de varianza en el ajuste de referencia, antes de considerar su distancia al centro en $\log P$. El exponente estimado depende también de haber impuesto $5/3$ en la normalización por masa. La pendiente libre no prueba el coeficiente absoluto. Con la predicción de GR completamente fijada, el contraste en $p$ es 12,90 para ocho filas bajo la diagonal adoptada. Reproduje $\langle\kappa\rangle=0,11142\pm0,04428$ con los pesos del cociente. No es una medición de disipación de marea, pues el numerador observado figura también en los pesos y no se modeló la selección.

Una prueba de mayor alcance exigiría un conjunto definido por propiedades previas al cronometraje, con no detecciones y períodos buscados en ambos sentidos, masas inferidas sin usar $\dot P$, modelos de mareas por objeto y verosimilitudes multimodales. Ajustaría simultáneamente normalización, exponente y dispersión intrínseca. Las cinco mediciones son compatibles con GR y tienen valor de catálogo. Los datos no discriminan por sí solos entre GR puntual y GR más disipación moderada.

### Cinemática y aceleraciones

Recalculé $\dot P_{\rm Shk}=P(\mu_{\alpha*}^2+\mu_\delta^2)d/c$ con μ en radianes por segundo. Para $\dot P_{\rm Gal}=P\,\hat n\cdot(\mathbf a_\star-\mathbf a_\odot)/c$ transformé las direcciones a coordenadas galácticas, usé curva plana de 236 km/s, $R_0=8,178$ kpc y término vertical $a_z=-10^{-10}z[2,27/\sqrt{z^2+0,324^2}+0,368]$ m/s² con $z$ en kpc. Este es el modelo de comparación del paquete. Muestro las distancias adoptadas y, por separado, la inversión diagnóstica de $\varpi_{\rm corr}=\varpi-{\tt tentative\_parallax\_bias}$ cuando es positiva. Las componentes de movimiento y la paralaje están redondeadas solo para lectura.

| Fuente | μ α*, δ (mas/año) | Paralaje corregida (mas) | d adoptada (kpc) | Shk | Gal | Total | Total usando $1/\varpi_{\rm corr}$ |
|---|---|---:|---:|---:|---:|---:|---:|
| J0722 | −5,986 / +4,497 | 0,891 ± 0,164 | 0,928 | +1,798 | −0,234 | +1,563 | +1,915 |
| J2029 | −7,646 / −12,686 | 1,761 ± 0,576 | 2,020 | +13,480 | −3,127 | +10,353 | +2,924 |
| J1749 | −13,194 / +0,328 | −0,725 ± 0,558 | 1,550 | +10,402 | −2,084 | +8,318 | — |
| J1901 | +3,106 / +4,768 | 1,130 ± 0,061 | 0,831 | +1,592 | −4,709 | −3,116 | −3,281 |
| J0538 | −1,743 / −6,008 | 1,294 ± 0,169 | 0,684 | +0,564 | +0,374 | +0,938 | +1,054 |
| J1539 | −2,244 / −3,355 | 0,488 ± 0,343 | 2,340 | +0,384 | −3,379 | −2,995 | −2,878 |
| J0651 | −1,805 / −7,502 | 0,837 ± 0,228 | 0,933 | +1,033 | +0,063 | +1,095 | +1,403 |
| J0533 | +1,019 / +3,631 | 0,589 ± 0,192 | 1,740 | +0,742 | −0,755 | −0,013 | −0,027 |
| Gaia22ayj | −4,051 / +2,732 | 0,294 ± 0,164 | 2,500 | +0,814 | −0,841 | −0,027 | +0,139 |
| J0643 | −0,521 / +0,977 | 0,371 ± 0,120 | 2,130 | +0,140 | +2,103 | +2,244 | +2,778 |

**Las cuatro últimas columnas están en $10^{-16}$ s/s.** Para Gaia22ayj corresponden al reloj óptico. Se resta el total de la derivada observada para inferir la intrínseca. El mayor cociente absoluto sobre el valor observado de las ocho DWD es $3,54\times10^{-4}$ en J2029 y sobre el predicho por GR $3,83\times10^{-4}$ en J1749. El límite $1,2\times10^{-4}$ que figura en la prosa contradice hasta la propia tabla P2. La conclusión práctica de pequeñez sobrevive.

No existen distancias DR4 exactas para estos objetos y la aceleración depende del potencial supuesto. La paralaje de J1749 es negativa y varias tienen incertidumbre grande. En J2029 la inversión ingenua da 0,568 kpc frente a 2,02 kpc de [Burdge, tabla 4](https://arxiv.org/pdf/2009.02567#page=13). Hace falta una posterior de distancia antes de emplear una SNR precisa. El supuesto universal de exceso astrométrico nulo también falla en J1749 (1,01986 mas) y J1539 (0,86864 mas). RUWE de 0,942–1,042 e IPD de picos múltiples cero no excluyen un tercero lejano, poco luminoso o visto en proyección desfavorable.

Como orden de magnitud, imitar todo el $p$ de J0722 por aceleración radial exigiría $c|\dot P|/P\simeq6,5\times10^{-7}$ m/s². Una masa solar a unos 96 ua alcanza esa aceleración en proyección máxima. Un arco corto de tal órbita puede parecer parabólico y una efeméride sola no lo excluye. Es una degeneración posible, sin evidencia positiva de ese compañero. Contrastar velocidades sistémicas, aceleración astrométrica, derivadas superiores y tiempos de ambos eclipses. También pueden intervenir mareas, desplazamientos por iluminación, excentricidad residual con precesión o actividad magnética. La naturaleza de las componentes y el signo colectivo informan sus probabilidades, sin excluirlas universalmente.

### LISA a cuatro años

Rehice el cálculo con $f=2/P$, $T=4\times365,25$ días, brazos de $2,5\times10^9$ m, $f_*=19,09$ mHz, ruido óptico y de aceleración más confusión galáctica de cuatro años de [Robson, Cornish y Liu, ecuaciones 9–18 y tabla 1](https://arxiv.org/pdf/1803.01944). La curva de ruido equivalente $S_n$ utilizada lleva respuesta promedio de dos canales, $3/10$ a baja frecuencia. Para evitar ambigüedad de convención mantengo las masas equivalentes, inclinaciones y distancias P2 en las dos primeras comparaciones.

$$
A=2(G\mathcal M/c^3)^{5/3}(\pi f)^{2/3}c/d,\qquad
F_i=(1+\cos^2 i)^2/4+\cos^2 i.
$$

P2 usa $h_c=A\sqrt{2 f T F_i}$ y $\rho=h_c/\sqrt{fS_n}$. Con amplitudes de pico $H_+=A(1+\cos^2 i)$, $H_\times=2A\cos i$ y densidad espectral **unilateral** equivalente de dos canales, la integral del filtro adaptado da $\rho^2=T(H_+^2+H_\times^2)/S_n=4A^2TF_i/S_n$. Con esta convención $h_c=A\sqrt{4fTF_i}$ y ambas cifras crecen por $\sqrt2$. Una convención de un solo canal requeriría su propio ruido. Hay que declarar la combinación de canales y la definición de amplitud antes de adoptar la normalización.

| DWD | f (mHz) | A en $10^{-23}$ | $h_c$ P2 / dos canales en $10^{-20}$ | ρ P2 reproducida / dos canales | ρ dos canales con masa de modelo |
|---|---:|---:|---:|---:|---:|
| J0722 | 1,406 | 12,08 | 3,60 / 5,09 | 7,46 / 10,55 | 9,87 |
| J2029 | 1,597 | 4,65 | 1,49 / 2,11 | 4,24 / 6,00 | 5,84 |
| J1749 | 1,261 | 6,27 | 1,80 / 2,55 | 2,95 / 4,18 | 3,80 |
| J1901 | 0,821 | 8,77 | 2,01 / 2,84 | 1,69 / 2,39 | 2,47 |
| J0538 | 2,308 | 30,94 | 12,03 / 17,01 | 86,74 / 122,67 | 94,52 |
| J1539 | 4,822 | 10,75 | 6,11 / 8,65 | 70,85 / 100,20 | 92,46 |
| J0651 | 2,614 | 18,78 | 7,69 / 10,88 | 68,38 / 96,70 | 83,41 |
| J0533 | 1,621 | 6,46 | 2,56 / 3,62 | 7,56 / 10,70 | 9,08 |

Las pequeñas diferencias con P2 son compatibles con el redondeo de las masas. Para J0538 con AF→G se esperaría $\rho\simeq111$ con la misma distancia y convención de dos canales. Para J2029 sustituir la distancia por la inversión puntual de Gaia lleva la SNR con masa P2 de 6,00 a 21,34. Estas son previsiones con respuesta promediada en cielo y polarización. La SNR individual dependerá de respuesta temporal, posición, polarización, operación y fondo galáctico. El conjunto no acredita ocho binarias de verificación detectables con igual confianza.


## 8. Reproducción en frío y semántica de la escala

Trabajé en copia desechable bajo el directorio temporal de Windows. El paquete original solo se leyó. Los dos comandos solicitados se ejecutaron con Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0 y Matplotlib 3.10.8. Las comprobaciones externas de R1 tienen dependencias adicionales y están separadas de este ensayo.

~~~text
python -B -W error::RuntimeWarning -W error::DeprecationWarning reproduce_all.py
python -B verify_bundle.py --verify-sums
~~~

| Comprobación | Resultado |
|---|---|
| Ejecución en frío | retorno 0, 110,49 s, 0 avisos observados, stderr 0 B |
| Verificación | retorno 0, 1,32 s, 0 avisos observados, stderr 0 B |
| Verificador del autor | 10 sistemas, 9 dictámenes, 8/8 contrafactuales, 4/4 PNG y 39 archivos de manifiesto |
| SHA-256 externo antes y después | 40/40 en el original y 40/40 en la copia, incluyendo el propio manifiesto. Cero cambios de nombre, contenido o archivos adicionales |
| SHA-256 de `SHA256SUMS.txt` | `e1256f92cad5c3a23e644715d337fa0942de427225423ad02796aaa8ed5e427f` |

La paridad de bytes queda demostrada en este entorno. No extiendo la comprobación a otras arquitecturas ni bibliotecas. El valor de 26,37 ms de la reproducción se apoya en una validación guardada. La prueba independiente con Astropy se realizó por separado en R1.

### Ejercicio dinámico de `classify_scale_v1()`

Importé la función de la copia sin modificarla. Los dominios declarados de clase, madurez y tipo coinciden con la v1.0. El orden de madurez es correcto y las ramas observadas solo producen E1 o E2. Con `benchmarks_pass=False` las seis familias quedan en E1. Varié señal total, señal Z+G, número de instalaciones, contraste de alias, límite nulo, resultado del control y signo en una malla factorial de 2.304 combinaciones por cada una de las dos familias de DWD, 4.608 en total. No encontré descensos de madurez al mejorar un eje en esa malla. Esto no demuestra coherencia científica del clasificador. El separador escrito en JSON y prosa es un punto ordinario en vez del punto medio exigido.

| Contrafactual ejecutado | Respuesta efectiva | Consecuencia |
|---|---|---|
| J0538 con $p=+9,526$, discrepancia 9σ y ganancia 15,7× | S · E2 · [PHYS] | La rama de resolución de anomalía no comprueba el signo y solo narra la discrepancia. |
| Misma rama con el valle medido Δ 3,158 | A · E1 · [PHYS] | La promoción sellada se pierde con el propio criterio del autor. |
| DWD nueva con discrepancia GR de 9σ y los demás controles favorables | A · E2 · [PHYS] | Puede probar una derivada. La causa GR exigiría otro dictamen. Si el signo es positivo baja a C · E1 · [PHYS] con lista de bloqueos vacía. |
| Ocho DWD, tres nuevas sobre el umbral, $\alpha=0\pm1$ | S · E2 · [PHYS] | El criterio premia la compatibilidad causada por imprecisión. Ignora la potencia frente al modelo plano y la procedencia de las masas. |
| Control externo máximo de 18,32 s en la infraestructura | A · E1 · [INFRA] | La promoción a S depende del subconjunto fijado por nombre. R1 limita E2 a las convenciones verificadas. |
| J0643 con Z+G de 0,28 y desplazamiento cero, o con +37,6 s | C · E1 · [NULL] o B · E2 · [NULL] | Se exige un desplazamiento grande para promover el nulo y se asigna origen intrínseco a cualquiera de los signos. |

La rama de Gaia22ayj tampoco recibe un parámetro de salto. Recomiendo clasificar por separado medición, continuidad y mecanismo, exigir potencia y sensibilidad para los nulos, pasar el estado de los controles reales de cada sistema a la regresión y documentar el efecto científico exigido para S. El código de clasificación no debe convertir cortes de señal en una escala automática de impacto.

## 9. Figuras, tablas y relato

Inspeccioné los cuatro PNG en dimensiones nativas y cotejé los rótulos con `results_summary.json`, `REPORT.md`, `RED_TEAM_AUDIT.md` y las expresiones de trazado. Los cuatro archivos se regeneran exactamente. No encontré títulos cortados ni solapamientos de texto que impidan su lectura general. Sí hay recortes de contenido por límites de ejes, etiquetas densas y desacuerdos de significado.

| PNG original | Inspección y corrección |
|---|---|
| [Figura 1 — curvas plegadas](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2/figures/fig1_multifacility_eclipses.png), 4350 × 2460 | El título de J0538 dice **12x Refinement**. Hay barras en los límites del panel. Separar fases de mínimo físico de orígenes Fourier arbitrarios. Sustituir la «s» tras SNR por una cantidad adimensional inequívoca y aclarar qué serie suministra la plantilla. |
| [Figura 2 — O−C](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2/figures/fig2_15yr_oc_parabolas.png), 4350 × 2460 | J0538 dice **12x Refined**. Los puntos se obtienen buscando desfases en torno al modelo y desenvolviendo ciclos respecto a la solución. El acuerdo visual no es un segundo experimento. La banda futura usa solo $\sigma_{\dot P}(\Delta t)^2/(2P)$ y omite la covarianza de fase y frecuencia, los modos y la forma. Mostrar predicciones separadas y época de referencia. |
| [Figura 3 — perfiles, relojes y nulos](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2/figures/fig3_profile_clock_nulls.png), 4350 × 2460 | Las curvas son las de la malla gruesa. El eje vertical recorta contrastes altos. Solo hay cuatro barras TCB, falta +6,25 de J1539 para el total de cinco. El rótulo genérico de 15 años oculta 16,21 en J2029. Los símbolos de inyección J1749 y J0722 quedan apretados. Retirar «matched» hasta homogeneizar los ensayos. |
| [Figura 4 — población y LISA](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2/figures/fig4_gr_population_and_lisa.png), 4080 × 2760 | La leyenda 4a añade **Anomaly resolved (12x)**. Hay líneas guía próximas en el grupo central y el eje atribuye independencia espectroscópica. El panel 4b grafica módulos sin normalizar con curvas de masa, aunque el título cita la pendiente normalizada. En 4c el límite inferior $3\times10^{-21}$ deja fuera parte de la curva de sensibilidad. En 4d señalar cuándo termina G y el carácter condicionado del desfase de J0643. |

Otras diferencias de presentación incluyen J1901 15,34 frente a 15,35 años (el arco calculado es de 15,3449 años), J0722 23,7092 frente a 23,7091 min y J0538 14,4433 frente a 14,4434 min al mezclar períodos de catálogo y ajustados. Etiquetar época y definición. J1539 aparece con error de masa 0,000 por redondeo, aunque su error formal es aproximadamente 0,00019 M☉. Las discrepancias con consecuencias científicas son la omisión de G en J1901, el anclaje externo de J0538, la desigualdad cinemática, el máximo de residuos seleccionado y los intervalos truncados. No basta con reemplazar tres cadenas «12x».

## 10. Condiciones para una nueva ronda

1. **Datos y reloj.** Incluir los 84 G de J1901 o justificar su exclusión científica. Registrar por objeto las consultas, versiones, identificadores, filtros, asociaciones y datos disponibles descartados, incluidos PS1 de J0651 y Gaia22ayj. Integrar sobre los CCD reales y conservar la precisión completa de las épocas.
2. **Cronometraje.** Presentar perfiles continuos por modo, archivo y banda con geometría ajustada o marginalizada. Ampliar ventanas hasta cruzar los niveles de confianza. Publicar covarianzas y la identificación de cada mínimo. En J0538 contrastar los ocho tiempos CMO y solicitar o recuperar los tres GTC sin duplicar tiempos. En J1749 verificar la relación entre la conjunción de 2019 y la observación de 2020.
3. **Calibración.** Procesar señal, nulos e inyecciones con la misma selección, bloqueo, respuesta de exposición, optimización, exploración de ciclos y regla de promoción. Medir cobertura en ambos modos y efecto de los bloques temporales, de puntos faltantes y del corte de profundidad. Para significaciones altas justificar una distribución de referencia o limitar la declaración al alcance de las simulaciones.
4. **Física.** Retirar «prueba empírica» y «masas espectroscópicas independientes» hasta construir la comparación sin circularidad. Corregir J0651 y el origen de los $T_0$. Conservar la comparación con GR en calidad de consistencia. Indicar la normalización de LISA y propagar distancia e inclinación. Evitar derivar ausencia de tercero o causa del desfase de disco de un ajuste nulo.
5. **Presentación y grado.** Generar rótulos, tablas y texto desde la misma versión del resultado. Publicar la prueba predictiva que separa modos, incluido el número entero de ciclo y el intervalo de tiempo observable. Congelar el modelo antes de contrastarlo con nuevas épocas. Repetir P2 y la inspección de figuras en un paquete nuevo.

**Recomendación final.** Una publicación defendible puede centrarse en la recuperación de curvaturas ópticas multiarchivo, el efecto de integrar correctamente las medidas de Gaia y la extensión de Gaia22ayj. Las afirmaciones de prioridad universal, exceso de masa resuelto y prueba independiente de la gravitación deben quedar fuera de la versión actual. La decisión es de revisión mayor porque hay resultados científicamente útiles que sobreviven a los controles.

### Material de comprobación

El [suplemento numérico R1](ASTRA_AUDIT_LISA_DWD_GW_DECAY_R1_SUPLEMENTO.zip) contiene los datos públicos recuperados, huellas, versiones de entrada para el cálculo, fuentes del ajuste independiente, superficies 1D y 2D, omisiones, simulaciones, ensayos de sensibilidad y resultados del replay. `LEEME.md` documenta unidades, ficheros, índices y dependencias. Se ha comprobado el ZIP y se ha recompilado el ajuste AF→G desde su extracción, con MinGW disponible en PATH. No contiene binarios ejecutables ni los artículos. Es un adjunto local y la regla `*.zip` del repositorio lo excluye de Git. La lista bibliográfica incluye las huellas de los PDF examinados. SHA-256 del suplemento `f58e88e449011fe3f5b0894a321eb7683acd81e83837df6ab1984ed40aee5abc`.

**Estado de la copia temporal.** La revisión automática de permisos bloqueó por política el borrado recursivo del directorio de trabajo. Se conserva en `C:\Users\djime\AppData\Local\Temp\astra43_r1_27d9f6b8`, con la reproducción en `replay`. La denegación no especificó otra causa. El original y los dos entregables se verificaron de nuevo después del bloqueo.
