VERDICT: ASTRA_NEEDS_FIX | Consistencia cuadrupolar GR (8/5 DWDs LISA): B · E1 · [POP] | ZTF J0722-1839 (dP/dt): A · E2 · [PHYS] | ZTF J0538+1953 (9-CCD AF->G y CMO 2025): A · E2 · [PHYS] | ZTF J2029+1534 (dP/dt): A · E1 · [PHYS] | ZTF J1901+5309 (+84 G, dP/dt): A · E1 · [PHYS] | ZTF J1749+0924 (dP/dt): B · E1 · [PHYS] | Estándar relojes y 9-CCD AF->G (DR4+PS1+ZTF): A · E2 · [INFRA] | Gaia22ayj (pre-estallido DR4): A · E2 · [OBJ] | ZTF J0643+0318 (control acretante): B · E2 · [NULL]

# Arbitraje científico independiente R2 · Wave 8, frente 43

**Revisión mayor antes de certificar P2.** 20 de diciembre de 2026. Expediente [R2](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/REPORT.md), [resultados numéricos](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/results_summary.json), [anexo de los autores](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/RED_TEAM_AUDIT.md), [R1](ASTRA_AUDIT_LISA_DWD_GW_DECAY_R1.md) y [escala v1.0](../../DISCOVERY_CLASSIFICATION_SCALE.md). Revisé los dos originales en lectura. Ejecuté los cálculos sobre una copia aislada. El apéndice permite repetir los contrastes numéricos decisivos.

**La integración AF→G es físicamente adecuada y recupero las dos curvaturas más sólidas.** El replay reproduce 55/55 archivos. Quedan tres problemas que cambian el uso científico de los resultados.

1. **Las ventanas predictivas son demasiado estrechas.** En J0538, la desviación típica de O−C en 2030 pasa de 4,38 a 7,48 s al invertir la curvatura en unidades bien escaladas y comprobar el paso. En J2029 el modo rival sigue a solo Δ ≈ 1,95.
2. **La simulación publicada calibra otro ajuste.** Al pasar los propios datos por el procedimiento de simulación, J2029 cambia de modo y J1901 cambia en 0,405 unidades de derivada. El porcentaje denominado cobertura mide una ventana fija. Mi prueba con idéntico estimador local para datos y simulaciones recupera el signo, con límites distintos.
3. **La predicción CMO de J0538 funciona, pero la comparación omite un rival.** Los ocho mínimos dan χ² = 5,07 frente a 72,56 para los dos óptimos seleccionados. Otra solución de 4,4 s da 3,73 con el mismo desfase libre. La justificación más fuerte de AF→G procede de la construcción de la fotometría y del ajuste del archivo.

En todo el informe $p=\dot P/(10^{-12}\,\mathrm{s\,s^{-1}})$, $p<0$ indica acortamiento. Z, G y PS1 significan ZTF, Gaia DR4 y Pan-STARRS1. Las épocas baricéntricas están en TDB. «Publicado» aplicado a R2 designa lo depositado en el paquete. Los arcos de las ocho binarias desprendidas abarcan aproximadamente 14,44–16,21 años.

## 1. Qué queda en pie y qué se puntúa

La línea inicial conserva los nueve grados propuestos **solo para las afirmaciones acotadas de esta tabla**, incorporando las pruebas adicionales de esta revisión. La clase mide el impacto de la afirmación que sobrevive. El grado mide la evidencia, con orden estricto E1 < E2 < E3 < E4. Reservo E3 para validación externa de ese mismo resultado y E4 para confirmación física decisiva. Varios instrumentos, un árbitro interno y una muestra ya conocida siguen dentro de una investigación.

| Afirmación admisible | Dictamen | Límite y prueba que cambiaría la decisión |
|---|---|---|
| Pendiente normalizada en los cinco objetos menos circulares, con ocho como contexto | B · E1 · [POP] | Acota una propiedad de una selección dirigida. Para A harían falta una relación reutilizable con selección, masas y modos propagados, y un cambio demostrable en las predicciones. |
| J0722 tiene curvatura óptica negativa del orden de −2,92 en el modelo integrado | A · E2 · [PHYS] | Se sostiene sin PS1 y en los nulos locales. La barra como error total, la identidad de la primaria y la atribución exclusiva a ondas gravitatorias quedan abiertas. Un mínimo con color e identidad inequívocos puede refutar la efeméride. |
| J0538 tiene una solución AF→G próxima a −8,60 que predice los mínimos CMO | A · E2 · [PHYS] | Reutilizable para cronometraje. La ganancia exclusiva, el error total y una masa dinámica independiente exceden la prueba. Contrastar tiempos individuales GTC y nuevas épocas congeladas. |
| J2029 tiene dos efemérides predictivas candidatas | A · E1 · [PHYS] | Separación útil para seguimiento. Hay que resolver el modo con un nuevo mínimo y conservar su probabilidad de confusión. |
| J1901 aporta un candidato con 84 G recuperados | A · E1 · [PHYS] | La predicción depende del arco temprano de PS1, del color y del estimador. Requiere validación independiente de ese arco o una época tardía precisa. |
| J1749 aporta una restricción candidata | B · E1 · [PHYS] | Faltan la identificación del mínimo CHIMERA, la covarianza de la efeméride y estabilidad frente a geometría y ruido. |
| Procedimiento reproducible de relojes y respuesta AF→G en estas diez fuentes | A · E2 · [INFRA] | Las convenciones y el promedio se verifican. Para S hace falta cambiar una referencia o práctica compartida con efecto medido, comparable a las anclas Stripe 82 o la ampliación orbital de 2026 BT17 de la escala. |
| Gaia22ayj recupera el reloj óptico 3,94 años antes del inicio Z y favorece $p>0$ | A · E2 · [OBJ] | Extensión de un objeto conocido. Quedan por determinar la continuidad de fase y el mecanismo de frenado. |
| J0643 carece de detección en Z+G con sensibilidad alta a $p=\pm3$ para esta plantilla | B · E2 · [NULL] | El control continuo de §6 sostiene este límite condicionado. El 99,3 % como potencia del ajuste principal sigue en E1. El desplazamiento PS1 depende del modelo. |

La precisión absoluta de J0722 y J0538 entendida como intervalo con cobertura tras selección permanece en E1. El veredicto del conjunto exige además que las pruebas, las tablas y las predicciones sean válidas tal como se presentan.

## 2. Prioridad y controles de la literatura

**Corte vivo de SkyDex.** Comparé [el cierre R1 con la revisión observada en esta ronda](https://github.com/macrogrants/skydex/compare/e18f03fe12cb68719cd6a8b21990af722c6f8b1e...1f34ab5918deb24acabe426869e5ca01c1d95a7d). El [corte R2](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/data/gate_v0_live.json) de las 13:18:01 UTC fija `0577e7a5d28d6622758448e900edf19fe83dcf6e`. La consulta de las 14:25:04 UTC alcanzó `1f34ab5918deb24acabe426869e5ca01c1d95a7d`, commit de las 14:12:52 UTC, 39 commits desde R1 y 19 desde R2. Revisé 168 rutas de la diferencia, 140 parches disponibles y 148 archivos de texto completos. Quedaron fuera de esa lectura 20 rutas excluidas por formato. El último commit actualiza `findings/_timestamps.json`. De los 47 [PR abiertos](https://github.com/macrogrants/skydex/pulls?q=is%3Apr+is%3Aopen) de R1 permanecían 43 con idéntica revisión de cabecera. Los números 2575, 2578, 2579 y 2580 habían salido de la lista.

Busqué en rutas, textos, títulos y descripciones, con designaciones abreviadas, variantes de signos, identificadores Gaia y términos de binarias dobles y decaimiento. No encontré una medida previa de $p$ para J0722, J2029, J1749 o J1901 en el incremento. [BM-03](https://github.com/macrogrants/skydex/blob/e18f03fe12cb68719cd6a8b21990af722c6f8b1e/findings/code/ztf-three-ellipsoidal-compact-binaries/benchmarks.csv#L4) recupera el período de J1901 de 40,602 min. Véanse también [Coughlin et al.](https://arxiv.org/pdf/2004.00456) y [Burdge et al., tabla 3](https://arxiv.org/pdf/2009.02567#page=11), incluida la variante PTF de J2029. Los objetos son conocidos. **Prioridad provisional para las derivadas**. Actualicé búsquedas por fuente y revisé las publicaciones primarias pertinentes. El inventario de 53 PDF y las consultas de Zenodo son antecedentes del [suplemento R1](ASTRA_AUDIT_LISA_DWD_GW_DECAY_R1_SUPLEMENTO.zip). ADS/SciX sigue sin una comprobación exhaustiva. La búsqueda tampoco cubre texto en todas las imágenes ni cada propuesta cerrada sin integrar.

| Control | $p$ R2 simetrizado | Referencia y $p$ | Diferencia en errores combinados |
|---|---:|---|---:|
| J1539 | −23,669 ± 0,028 | [Burdge et al.](https://arxiv.org/pdf/1907.11291#page=27), −23,73 ± 0,05 | +1,07 |
| J0651 | −9,038 ± 0,146 | [Brown, Parmar y Kilic, §3.5](https://arxiv.org/pdf/2612.25616#page=6), −9,20 ± 0,06 | +1,03 |
| J0533 | −3,568 ± 1,156 | [Burdge et al.](https://arxiv.org/pdf/1910.11389#page=7), −3,94 ± 0,80 | +0,26 |
| Gaia22ayj | +2,722 ± 0,253 | [Rodríguez et al.](https://arxiv.org/pdf/2501.01490#page=4), +2,89 ± 0,12 | −0,60 |

Los cuatro pasan por discrepancia absoluta inferior a dos errores incluso manteniendo el corte relativo del 1 % de R1 en vez del 1,5 % de R2. Son diagnósticos con suma en cuadratura. En especial, Gaia22ayj comparte observaciones Z.

**Rectificación de mi R1 sobre J0651.** La [tabla 2 de Brown, Parmar y Kilic](https://arxiv.org/pdf/2612.25616#page=7) da −9,20 ± 0,15 por épocas. El ±0,06 procede del ajuste bayesiano global de velocidades radiales que excluye la época 4. Atribuí erróneamente esa precisión a una combinación con eclipses. Corregir también `brown2026_combined` en [los tiempos externos](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/data/external_timings.json). [Hermes et al.](https://arxiv.org/pdf/1208.5051) dan por separado −9,8 ± 2,8. El −8,96 sirve como inicialización. Al llevar R2 a BJD 2457753,375617 obtengo 765,20490235 s frente a 765,2048862(36) s, diferencia de unos 16 μs. Propagando conjuntamente frecuencia y derivada con la covarianza reescalada de §4 obtengo 12,26 μs de error local tras refinar, o +1,27 σ combinando con 3,6 μs de la referencia. También concuerda el período en ese pivote.

## 3. Procedencia, integración de Gaia y relojes

### Cotejo de filas y selección

Contrasté los CSV de [R2](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/data/archive_provenance.json) con las respuestas públicas conservadas en el suplemento R1, por identificadores y multiconjuntos de columnas comunes, preservando enteros y precisión decimal. Es una segunda lectura de las descargas, sin atribuirles una nueva fecha de consulta. Verifiqué los 16 campos astrométricos por fuente. De 15 516 filas Z del cono R1 entran 14 389 en los CSV, de 576 PS1 entran 572. Coinciden los 699 registros de campo y los 699 registros con vectores CCD. Las diferencias de `distance` en 72 y 62 filas PS1 de J0651 y Gaia22ayj corresponden a la consulta espacial. Se conservan los identificadores de detección y la fotometría. Las cuatro ausencias PS1 frente al cotejo corresponden a otros identificadores de objeto en J1901 (dos), J0538 y J0651.

| Sistema | Z CSV → ajuste | G / G sin marcas AF | AF válidos | PS1 CSV → ajuste | `objID` PS1 dominante cotejado | Máx. error relativo G × 10⁸ |
|---|---:|---:|---:|---:|---|---:|
| J0722 | 678 → 678 | 102 / 61 | 893 | 60 → 29 | `85611105895350151` | 5,838 |
| J2029 | 1056 → 1039 | 44 / 26 | 377 | 24 → 20 | `126693073428780744` | 6,037 |
| J1749 | 2051 → 2025 | 52 / 39 | 456 | 51 → 43 | `119292674803981331` | 7,141 |
| J1901 | 4872 → 4534 | 84 / 53 | 721 | 68 → 39 | `171792853559000466` | 7,968 |
| J0538 | 675 → 673 | 66 / 42 | 576 | 39 → 18 | `131860845113471532` | 9,236 |
| J1539 | 1578 → 1570 | 58 / 33 | 497 | 44 → 35 | `168552348840033677` | 9,174 |
| J0651 | 1263 → 1262 | 60 / 36 | 520 | 72 → 50 | `142481028889298349` | 7,692 |
| J0533 | 884 → 884 | 56 / 37 | 482 | 80 → 53 | `110580833836074313` | 6,983 |
| Gaia22ayj | 359 → 359 | 95 / 61 | 829 | 62 → 0, 33 de prueba | `80951263605706214` | 9,90193 |
| J0643 | 973 → 972 | 82 / 64 | 719 | 72 → 36 | `111961009032069607` | 9,671 |

Los diez ajustes `full` reúnen **15 018 observaciones** (13 996 Z, 699 G y 323 PS1). El control nulo J0643 usa específicamente Z+G. Siguen seis `unknown` PS1 en el inventario de R2, en J0722, J2029, J1749, J1539, J0533 y J0643. En J0651 se excluye el vecino `142481028891828848`. Sus **50 detecciones del objeto dominante sí participan** pese al estado `DIAGNOSTIC` del inventario. En Gaia22ayj las 33 son exclusivamente diagnósticas. Unificar inventario y [catálogo](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/data/targets_catalog.json). Registrar los centros, respuestas y exclusiones fila a fila, incluido el radio PS1 declarado de 3″ frente al cotejo R1 de 2″.

El [programa, líneas 253–477](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L253-L477), exige en Z `catflags=0`, exposición positiva y $0<\sigma_m<0,5$. Normaliza por el percentil 35 de magnitud por banda, impone suelo 0,015 y retiene flujos inferiores a 1,50 (2,50 en Gaia22ayj) y bandas con al menos 20 filas. El recuento publicado por filtro es anterior al último corte, por ejemplo 1055 frente a 1039 en J2029. `zi` queda en el inventario. En PS1 usa g/r/i, `psfQfPerfect>0.85`, flujo y error positivos con cociente menor de 0,45, percentil 70 por filtro, suelo 0,02 y agrupación posterior. Separar filtros exige seis filas por filtro. Hay que medir la pérdida de puntos de eclipse por profundidad o ausencia de detección. La estabilidad al cortar flujos altos cubre solo parte de la selección.

### Reconstrucción AF→G

Usé [el producto de campo](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry.html) y [el producto CCD](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry_ccd.html). Emparejé fuente y tránsito, reconstruí $\bar F=\sum_j F_j/\sigma_j^2\big/\sum_j1/\sigma_j^2$ con los errores AF originales y verifiqué `g_n_obs` en 699/699. Hay **6070 CCD válidos, 512 tránsitos con los nueve y 452 sin marcas AF**. Para nueve, la mediana del intervalo entre centros extremos es 38,873 s. Con la ventana de 4,4 s, la envolvente dura 43,273 s y la exposición sumada es 39,6 s. Se debe integrar cada base de la plantilla en cada CCD presente, aplicar sus pesos y formar **un residuo G por tránsito**. Esto sí lo hace R2.

**La tolerancia literal de la solicitud falla por redondeo en una fila.** Para Gaia22ayj, tránsito `21945730834908958`, obtengo $9,901928433\times10^{-8}$. Cumplen $9,90\times10^{-8}$ 698/699 tránsitos y 9/10 máximos por fuente. Cumplen $10^{-7}$ los 699 y las 10 fuentes. Es irrelevante para el decaimiento, pero conviene publicar el máximo sin truncarlo.

Volví a descargar el [ZIP de ESA](https://anonftp.cosmos.esa.int/pub/GAIA_PUBLIC_DATA/Gaia_DR4/gaia-dr4-coefficients-for-photometric-error-renormalization.zip). Coincide byte por byte con `errGaia` del suplemento R1, SHA-256 `5f77c4e58643d855f63cd8d1894b8c5bfc169fa9c2eafd85fc6308885cb1fd3f`. Crédito a ESA/Gaia/DPAC/CU5, Saad Ahmed y Dafydd Wyn Evans, *Gaia Data Release 4: Photometric calibrations and catalogue* de D. W. Evans et al.

Cotejé los 36 intervalos de cada tabla `AdditionalErrorsGfov` y `AdditionalErrorsGccd` con las copias ESA de R1 y [los coeficientes de DPAC/CU5](https://www.cosmos.esa.int/web/gaia/dr4-coefficients-for-photometric-error-renormalization). R2 añade en cuadratura la contribución por magnitud de campo en el ajuste principal y la individual en el diagnóstico por CCD. La normalización tiene suelo de 0,015. Tratar los CCD como independientes ignora correlaciones intratránsito.

**J1901, fuente `2134541781964072320`.** Recuperados 84 G, con 62/18/1/1/2 tránsitos de 9/8/7/6/3 CCD. El filtro por marcas deja 53. El recuento de 52 de R1 exigía además al menos ocho CCD. La explicación histórica de un error HTTP no se deduce de los datos. Para comprobar la [alerta de mayo de 2015](https://zenodo.org/records/24817700), decodifiqué OBMT con `(int(transit_id) >> 17) * 204800e-9 / 21600`. En el intervalo cerrado [2227,8, 2242,7] hay **0/699**. Los dos de J1901 en 2253,79974 y 2254,09576 quedan fuera.

### Pruebas de escala y exactitud baricéntrica

Tomé inicio UTC más media exposición en [ZTF DR24](https://irsa.ipac.caltech.edu/data/ZTF/docs/releases/dr24/ztf_release_notes_dr24.pdf#page=12), `obsTime` en el punto medio TAI de [PS1](https://outerspace.stsci.edu/spaces/PANSTARRS/pages/298812205/PS1%2BFAQ%2B-%2BFrequently%2Basked%2Bquestions) y conversión lineal IAU de TCB baricéntrico a TDB en Gaia. El pivote es la semisuma de las épocas extremas en doble precisión. Las épocas AF concuerdan con la conversión independiente a 0,0402 ms como máximo.

Con efeméride fija y sin suprimir penalizaciones negativas obtengo en χ² bruto por omitir TCB→TDB **+335,87858** (J0722), **+162,39108** (J0643 Z+G), **+50,12515** (J0651), **+27,46316** (J0538) y **+8,30596** (J1539). Suman **+584,1639**, o +584,17 sumando las cinco cifras impresas, +584,2 a un decimal. Los cinco valores son positivos pese al truncamiento a cero del programa. En PS1 se reajustan frecuencia, fase y derivada. Leer TAI como UTC penaliza +52,76 y +24,97 en J0722 y J1539, y sumar media exposición PS1 da +24,99 en J0722. Al estrechar tolerancias obtengo +52,75, +24,97 y +24,98. En J0722, al reajustar también el error de escala de Gaia sobre el conjunto, la penalización pasa de +335,88 a +93,48. Distinguir las ablaciones de G a efeméride fija de las de archivo completo reajustado. Se reutilizan datos en casos elegidos. No equivalen a significaciones gaussianas independientes.

Para una comprobación separada usé Astropy 8.0.3, pyERFA 2.0.1.5, efeméride interna y tablas IERS locales, posiciones y emplazamientos de R2, `t.tdb + t.light_travel_time(sc, kind="barycentric")`. Conservé máscaras, plantilla Z y modo, y reoptimicé los dos relojes localmente. La última columna es ERFA menos la versión portátil en $10^{-15}$ s/s, sobre las filas finales de `full`. El RMS PS1 de Gaia22ayj corresponde a la prueba aparte.

| Sistema | RMS Z (ms) | RMS PS1 (ms) | Cambio de derivada |
|---|---:|---:|---:|
| J0722 | 19,964 | 12,418 | +0,275 |
| J2029 | 17,717 | 19,698 | −0,790 |
| J1749 | 19,956 | 16,408 | −1,325 |
| J1901 | 7,295 | 6,327 | −0,638 |
| J0538 | 24,106 | 32,337 | +2,235 |
| J1539 | 10,811 | 8,684 | −0,169 |
| J0651 | 26,497 | 25,772 | +0,849 |
| J0533 | 25,158 | 24,157 | +1,659 |
| Gaia22ayj | 19,843 | 11,244 | +0,525 |
| J0643 | 25,097 | 22,278 | +3,174 |

Confirmo **32,34 ms RMS máximo** en PS1 y 74,914 ms absolutos en Z, ambos J0538. La malla de 1000 puntos MJD 55000–61000 del [registro ERFA](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/data/bjd_erfa_validation.json) da 26,37 ms RMS. El replay lee ese registro estático. El máximo guardado de $5,485\times10^{-15}$ satisface el techo pedido y mi ensayo da $3,174\times10^{-15}$. Los ensayos no son idénticos. En el registro portátil figuran −8,73691 para J0651 y −8,68284 para J0538, frente a −9,038 y −8,6011 finales. En J0651 el cociente $0,005485/0,1462=3,75\,\%$ contradice el «menos del 0,5 % en todos» del informe. También exceden 0,5 % J0538, J1539 y J0643 con las propias cifras guardadas. Publicar el generador ERFA con la selección final y corregir el porcentaje.

## 4. Cronometraje, modos y sensibilidad

### Perfiles locales y raíces

El [perfil principal](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L794-L979) fija las anchuras aprendidas en Z, integra dos trapecios y términos orbitales con seis coeficientes lineales por serie en las eclipsantes, y usa series de Fourier de orden 3 en J0533 y 4 en Gaia22ayj. La fase es $f_0 u-\dot P u^2/(2P_{\rm cat,d}^2)-\phi_0$, con $u=t-t_{\rm ref}$ en días. Usé $\Delta(p)=[\chi^2(p)-\chi^2_{\min}]/s$, $s=\max(1,\chi^2_{\min}/\nu)$. La raíz de Δ frente a cero es una medida de contraste. Su conversión a sigmas exige conocer la distribución de referencia.

La búsqueda principal explora 41 valores con nueve frecuencias en ±1 ciclo, afina 41 alrededor del mejor y pule hasta tres mínimos de la ventana. El nulo explora ±1,25 ciclos. R2 usa de verdad `brentq`, tolerancia absoluta $2\times10^{-15}$ en la derivada, expansión ×1,65 hasta 30 veces. Conviene devolver estado de fallo si se agotan, pues hoy devolvería el paso. Hay cruces en los diez casos. **Desaparecen el recorte de J0533 en ±0,750 y la cuantización de los errores**.

Recalculé mínimos locales variando frecuencia en $10^{-6}$ ciclos/día, fase en segundos y $p$ en sus propias unidades, con Powell más estricto, nuevo perfil de parámetros libres y raíces con tolerancia $10^{-6}$ en $p$. La última columna evalúa los dos extremos R2 en el perfil más preciso. Las pequeñas diferencias de centro no justifican presentar cada raíz como exacta.

| Sistema | $p$ R2 y errores inferior/superior | √Δ total / Z+G | Centro recalculado | Intervalo local Δ = 1 | Δ en extremos R2 |
|---|---:|---:|---:|---:|---:|
| J0722 | −2,9165 (−0,203/+0,202) | 11,75 / 9,90 | −2,91652 | [−3,11948, −2,71462] | 0,996 / 0,997 |
| J2029 | −2,8815 (−0,172/+0,135) | 5,40 / 4,94 | −2,89814 | [−3,05145, −2,74794] | 1,020 / 1,016 |
| J1749 | −2,3867 (−0,290/+0,303) | 4,53 / 4,10 | −2,38222 | [−2,70587, −2,05339] | 0,842 / 0,847 |
| J1901 | −1,1993 (−0,152/+0,140) | 9,24 / 2,64 | −1,20260 | [−1,35255, −1,05824] | 0,982 / 0,985 |
| J0538 | −8,6011 (−0,252/+0,156) | 18,19 / 15,84 | −8,60713 | [−8,85589, −8,44310] | 0,966 / 0,974 |
| J1539 | −23,6689 (−0,028/+0,028) | 52,91 / 52,37 | −23,66887 | [−23,69649, −23,64109] | 0,994 / 0,992 |
| J0651 | −9,0380 (−0,1515/+0,1410) | 16,48 / 14,88 | −9,04021 | [−9,18946, −8,89736] | 1,000 / 1,005 |
| J0533 | −3,5681 (−1,152/+1,160) | 3,03 / 2,36 | −3,56717 | [−4,71947, −2,40867] | 1,001 / 1,001 |
| Gaia22ayj | +2,7220 (−0,249/+0,257) | 9,87 / 9,87 | +2,72234 | [+2,47335, +2,97843] | 1,000 / 1,001 |
| J0643 con PS1 | −2,6531 (−0,3585/+0,3338) | 7,54 / 0,33 | −2,66569 | [−3,01140, −2,32030] | 1,001 / 1,006 |

**Modos.** `alias_dchi2=null` en ocho casos es la representación correcta de «no se halló un rival bajo este criterio». Se seleccionan mínimos interiores del barrido grueso separados en $p$ más de $\max(2,2\sigma_p,0,35)$. Los valles finos lejanos o superpuestos en $p$ pueden quedar fuera. En J0722 no aparece rival próximo. En J2029 recupero −3,8769 con Δ = 1,950409 en las coordenadas guardadas y −3,85018 con Δ = 1,93348 tras refinar ambos. En J0538 el rival AF→G publicado, −6,6249, está a Δ = 84,49. El ensayo de ±10 ciclos a $p$ fijo deja libre la frecuencia y puede volver al original. En J1901 una semilla a −1 acaba a −0,000010 ciclos, en J0533 una a −2 acaba a +0,000084 y en Gaia22ayj una a −1 acaba a +0,000053. Registrar el ciclo final y acotar cada rama antes de proclamar unicidad.

### Archivo, banda, forma y omisiones

Con Z sola obtengo en el orden de las cinco primeras filas los pares $(p,\sqrt{\Delta})$ de (−3,007, 3,19), (−1,681, 1,86), (−2,892, 2,47), (−0,715, 1,98) y (−8,926, 13,14). En J0722 la elección zg o zr junto a G y PS1 da −2,675 o −3,034. Separar PS1 da −3,251 y ajustar CCD individuales, −2,558. En J1901 zg y zr dan −1,124 y −1,393. El descenso a 2,64 sin PS1 importa pese a los 84 G. Al separar PS1 se pierde g en J2029 (−2,359) y en J0538 solo sobrevive r. Cambian a la vez color y muestra. Un Fourier de orden 4 puede perder los flancos rápidos del eclipse.

El ensayo de omisión del paquete toma cinco flujos bajos de PS1 y G y cuatro intervalos de Z. Reajusté los dos modos de J2029 tras omitir, de una en una, **las 20 filas PS1**. El mayor desplazamiento del principal se da al retirar BJD 2456487,052596309, flujo normalizado 1,10443. Queda $p=-2,32495$, fuera del rango [−2,97, −2,83] de la tabla 4a. Las fases centrales son 0,88845 y 0,90904, fuera de eclipse en ambas ramas. La observación condiciona la estimación del flujo fuera de eclipse. No hay motivo para descartarlo. Hay que medir la influencia de todos los puntos y las noches.

También liberé las cuatro anchuras junto a frecuencia, fase y derivada con SLSQP, en milésimas de ciclo para las anchuras y con los límites de R2, incluidos los valores límite a precisión numérica. Son soluciones locales de sensibilidad. Para J0722, J2029 (dos ramas), J1749, J1901 y J0538 obtuve **−2,941, −2,928/−3,928, −1,989, −1,214 y −8,551**. Varias anchuras llegan a un límite. En J1749 el χ² baja de 2285,81 a 2276,49 y el centro sale del intervalo condicional. En J0538 baja de 1324,57 a 1265,23 y el χ² CMO sin desfase libre pasa a 4,68. Retener una plantilla Z es defendible como análisis condicionado. Falta perfilar la forma y la asimetría por modo, archivo y banda para dar errores totales.

**La tabla 3a mezcla cambios de exposición y de plantilla.** [La llamada del programa](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L2872-L2881) impone `ellip` a los cinco objetos secundarios. Solo J0533 tiene ese modelo principal. Repetí los ajustes locales preservando la plantilla principal de cada objeto. El orden de cada terna es exposición única de 4,4 s, G sin marcas AF y CCD individuales.

| Sistema | Terna R2 | Misma plantilla que en el ajuste principal |
|---|---|---|
| J1539 | −23,745 / −23,814 / −23,762 | −23,663 / −23,666 / −23,706 |
| J0651 | −9,705 / −9,716 / −9,749 | −8,991 / −9,044 / −9,011 |
| Gaia22ayj | +2,780 / +2,463 / +2,908 | +2,718 / +2,142 / +2,912 |
| J0643 | −3,389 / −3,613 / −4,040 | −2,655 / −2,665 / −2,520 |

Esto cambia la interpretación de la sensibilidad de J0651 y del control acretante. Los centros AF→G principales de la tabla anterior se calcularon con su plantilla correcta.

### Covarianzas y ventanas de predicción

**Bloqueo cuantitativo de P2.** [El cálculo de covarianza](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L746-L791) diagonaliza la Hessiana en ciclos/día, ciclos y s/s y eleva todos los autovalores al menos a $10^{-12}\lambda_{\max}$. La escala numérica de $\dot P$ domina ese umbral. Se pierde información sobre fase y frecuencia de forma dependiente de las unidades. En J2029 la incertidumbre de fase convertida a tiempo cambia de 0,00012 a 2,022 s y en J0538 de unos 0,00004 a 1,131 s **con los mismos centros y pasos**.

Calculé las diferencias centradas en variables reescaladas con $B=\mathrm{diag}(10^{-6},1/P_{\rm fit,s},10^{-12})$. Para una Hessiana $H$ de $\chi^2/s$ en unidades físicas, $C=2B(B^\mathsf{T}HB)^{-1}B^\mathsf{T}$. Propagué con el gradiente de fase convertido a segundos $g=P_{\rm fit,s}(-u,1,u^2/(2P_{\rm cat,d}^2))$ y $\sigma_t=\sqrt{g C g^\mathsf{T}}$, manteniendo fija la referencia lineal. La primera comparación aísla el problema de unidades. La última vuelve a optimizar y reduce los pasos a una décima parte.

| σ local de O−C en s, 2028 / 2030 | R2 | Inversión reescalada, mismo paso | Mínimo afinado, paso / 10 |
|---|---:|---:|---:|
| J0722 | 4,78 / 6,99 | 5,54 / 8,32 | 5,53 / 8,32 |
| J2029 | 4,01 / 5,71 | 5,15 / 7,64 | 5,28 / 7,88 |
| J1749 | 5,95 / 8,62 | 7,07 / 10,74 | 7,11 / 10,79 |
| J1901 | 1,40 / 2,06 | 1,60 / 2,52 | 1,61 / 2,55 |
| J0538 | 3,06 / 4,38 | 4,97 / 8,50 | 4,46 / 7,48 |
| J1539 | 2,48 / 3,64 | 3,21 / 4,65 | 3,24 / 4,68 |
| J0651 | 7,37 / 10,57 | 8,73 / 12,72 | 8,61 / 12,58 |

En las cinco primeras filas, pasar de 1/10 a 1/20 cambia cada resultado menos de 0,02 s. El rival J2029 da 5,77 / 9,09 s. Son incertidumbres **locales**. Faltan la mezcla de modos, forma, calibración y, si se interpreta O−C respecto a una recta también estimada, su covarianza cruzada. Exigir invariancia al cambiar unidades y acuerdo con simulaciones de tiempos antes de difundir las ventanas.

## 5. Qué calibran los bloques de 30 días

El [generador y los ajustes de R2](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L986-L1167) conservan residuos de la alternativa y cambian su signo según $\lfloor(t-\min t)/30\rfloor$ por serie. Mantienen amplitudes y dependencia dentro de cada bloque, con simetría de signo supuesta. Pueden romper correlaciones entre bandas o a través de un borde. Confirmo 300 nulos y 100 reinyecciones por objeto. Algunos comentarios antiguos todavía dicen 120 o Newton.

**Hay una rutina común para los lotes, pero el cálculo de las tablas 2 y 4b difiere.** El segundo usa 31 derivadas, 17 frecuencias en ±0,32 ciclos, cinco fases, Powell corto (hasta cinco iteraciones, tolerancias 0,002 y 0,01) y otra semilla si la separación de χ² bruto es menor de 18. El barrido principal usa la ventana mayor de §4 y un refinamiento más exigente. El nulo simulado parte del óptimo de derivada cero del conjunto. La señal y el índice cero parten del anclaje Z. No se repiten la selección, la estimación de la forma Z, la búsqueda completa de ciclos ni la promoción. Un dato del propio paquete basta para medir el efecto.

| Sistema | Δ principal | Δ índice 0 | $p$ índice 0 | Diferencia absoluta en $p$ | Nulo R2 p95 / máx. | Fracción en ventana fija R2 |
|---|---:|---:|---:|---:|---:|---:|
| J0722 | 138,14 | 136,27 | −2,8804 | 0,0361 | 2,39 / 5,63 | 66 % |
| J2029 | 29,15 | 31,27 | −3,8548 | 0,9733 | 3,22 / 7,08 | 37 % |
| J1749 | 20,55 | 24,38 | −2,3346 | 0,0521 | 7,04 / 11,76 | 44 % |
| J1901 | 85,46 | 73,40 | −1,6047 | 0,4054 | 5,75 / 11,27 | 26 % |
| J0538 | 330,93 | 454,70 | −8,5551 | 0,0460 | 3,23 / 8,65 | 92 % |

El cambio de J2029 supera seis errores simetrizados de la rama preferida. En J0538 la derivada apenas cambia y el contraste aumenta en un 37 %. `cov_1s` cuenta estimadores recuperados dentro de los errores **originales** trasladados alrededor de la inyección. La cobertura de un intervalo exige calcular en cada réplica si su propio conjunto de confianza contiene la verdad inyectada.

### Contraste independiente y condicionado

Conservé cargas, geometría Z y máscaras de R2 para aislar el estimador. Programé otra integral trapezoidal, armónicos integrados, reducción AF ponderada, proyección de coeficientes lineales y jacobiano analítico. Ajusté con mínimos cuadrados por región de confianza y el mismo conjunto de inicios locales en datos, nulos e inyecciones (cero, solución primaria y también rival en J2029). Incluí el nulo en la alternativa. Usé semilla 20261221 + 101 veces el índice del catálogo, el mismo esquema de signos y el mismo escalado de χ². Invertí el contraste en cada reinyección mediante $\Delta_j(p_{\rm inyectado})\leq1$ después de reajustar los parámetros libres. Es una calibración local para objetos y plantillas elegidos. El apéndice conserva el cálculo.

| Sistema | Δ observado | Δ nulo p95 / máx. | Excedencias | $p$ recuperado, percentiles 16 / 50 / 84 | Cobertura local |
|---|---:|---:|---:|---|---:|
| J0722 | 138,141 | 2,913 / 7,290 | 0/300 | −3,084 / −2,927 / −2,742 | 73/100 |
| J2029 | 29,168 | 2,740 / 6,545 | 0/300 | −3,105 / −2,914 / −2,807 | 84/100 |
| J1749 | 20,555 | 6,678 / 11,296 | 0/300 | −2,855 / −2,317 / −1,851 | 65/100 |
| J1901 | 85,461 | 4,239 / 7,520 | 0/300 | −1,405 / −1,236 / −1,082 | 62/100 |
| J0538 | 330,697 | 3,326 / 8,567 | 0/300 | −8,670 / −8,607 / −8,460 | 85/100 |

- En ambos experimentos, por objetivo, 0/300 da rango mínimo $1/301=0,003322$ y límite binomial superior unilateral del 95 % $1-0,05^{1/300}=0,009936$ bajo muestreo independiente del generador. No procede agrupar los cinco, inferir probabilidad cero ni extrapolar a una búsqueda global.
- Inyecté además 100 realizaciones de J2029 a −3,8769. Obtuve percentiles −4,017 / −3,741 / −3,297 y cobertura 62/100. Con frontera descriptiva −3,45, cruzan 7/100 desde la primaria y 23/100 desde la rival. La confusión es asimétrica.
- Repetí 100 nulos y 100 señales por caso con bloques de 7 y 90 días. En J0722, J0538 y J1749 hubo 0/100 excedencias en cada combinación. Las coberturas para 7/30/90 días fueron 79/73/68 %, 79/85/85 % y 64/65/72 %. El error de muestreo de cada fracción es de varios puntos porcentuales.
- El signo sobrevive estos ensayos. El alcance se limita a plantillas fijas y entornos locales de los modos. Para calibrar la búsqueda de R2 hay que repetir su estimador completo, simular pérdidas por profundidad antes de los cortes, conservar correlaciones entre bandas y evaluar la selección y la promoción finales.

## 6. Pruebas que distinguen interpretaciones

### Los cinco tiempos externos y la identidad de los mínimos

Contrasté las épocas de [Burdge et al., tabla 3](https://arxiv.org/pdf/2009.02567#page=11) y la bitácora de [la tabla 7](https://arxiv.org/pdf/2009.02567#page=29). El residuo es publicado menos calculado, reducido al ciclo más próximo. Asocio el instrumento a la observación documentada. Una época de efeméride puede distar de la noche que la determina.

| Fuente | Instrumento y noche de la bitácora | BJD menos 2400000,5 | σ publicada (s) | Residuo (s) |
|---|---|---:|---:|---:|
| J0722 | NTT/ULTRACAM, 26-01-2020 | 58874,1823868 | 0,095 | −710,141 a fase 0, +1,133 a fase 0,5 |
| J2029 | Hale/CHIMERA, 01-10-2019 | 58757,255378 | 4,752 | −0,197 |
| J1749 | Hale/CHIMERA, 15-07-2020 | 58634,41086 | 1,728 | −18,412 en la época tabulada |
| J1901 | Hale/CHIMERA, 08-08-2019 | 58703,3738042 | 0,268 | +0,627 |
| J0538 | GTC/HiPERCAM, 04 y 08-09-2019 | 58734,23560684 | 0,042 | −1,014 |

En J0722 la diferencia de medio período es real en la asignación del mínimo, compatible con profundidades semejantes. El máximo absoluto de 1,13 s se refiere a cuatro sistemas después de esa elección. Comparar residuos con los errores publicados solos omite la incertidumbre de la predicción. Para cada $T_0$ hacen falta escala, identidad, ciclo y matriz temporal.

**J1749.** La conjunción publicada es de 31-05-2019. A 22 367 ciclos su propagación da −6,1575 s. Se reproduce $-6,1575/9,8415=-0,626$ usando solo $N\sigma_P$. Con el error de época de 1,728 s y términos independientes ya serían 9,99 s en el denominador. Faltan $2N\,\mathrm{Cov}(T_0,P)$ y el error del predictor. Más importante, el instante propagado en BJD menos 2400000,5 de 59044,99905465 corresponde en Palomar aproximadamente al **14-07-2020 a las 23:51 UTC**, con el Sol a +36,6° y el objeto a +2,3°. Ese ciclo no puede ser el mínimo observado desde Palomar. Para los ciclos 22 378–22 390, entre 04:42 y 09:59 UTC del día 15, Sol por debajo de −18° y fuente por encima de 30°, la diferencia va de −6,151 a −6,144 s. La conclusión numérica apenas cambia. El 0,63 es un diagnóstico de propagación. La identificación del mínimo sigue pendiente de la hora real o la fotometría de CHIMERA.

### J0538 y los ocho mínimos de CMO

Cotejé los ocho tiempos y errores de [Antipin et al. 2025, tabla 3](https://arxiv.org/pdf/2511.01651#page=4). Cinco son de 2024 y tres de 2025. En orden de ciclo −25327, −25227, −8553, −4569, 0, 3392, 27042 y 28144, los residuos AF→G son **−2,44475, −3,83931, −0,75305, −0,65947, −0,44946, −0,70448, +0,27570 y +0,32268 s**. Usé los tiempos como BJD en TDB según el expediente. En el artículo de CMO figura BJD sin explicitar TDB. Conviene verificar esa escala con los autores antes de interpretar el desfase absoluto por debajo del segundo. Computé χ² con los errores de los mínimos, primero con predicción fija y luego restando la media ponderada por varianza inversa.

| Efeméride de archivo | $p$ | χ² fijo, 8 gl | Desfase (s) | χ² con desfase, 7 gl | Residuo HiPERCAM (s) |
|---|---:|---:|---:|---:|---:|
| AF→G, Z+G+PS1 | −8,6011 | 8,63611 | −0,42958 | 5,06980 | −1,01436 |
| AF→G, Z+G | −8,7826 | 13,173 | +0,249 | 11,978 | −1,413 |
| 4,4 s, óptimo de archivo de la tabla 3b | −9,5549 | 222,00999 | +2,78083 | 72,56375 | −2,24448 |
| 4,4 s, segundo modo del mismo perfil | −8,5256 | 9,54576 | −0,54853 | 3,73097 | −1,26423 |

La cifra **0,7243** es $5,06980/7$. La comparación más estricta, sin ajuste a CMO, da $8,63611/8=1,080$. Con la misma rutina [usada por R2](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L2856-L2866) y mallas 37 y 33, el segundo modo de 4,4 s queda a **Δ = 2,437** del primero en el archivo. Explica por qué la tabla 3a da −8,530 en un ajuste local y la 3b da −9,555 al buscar globalmente. Tampoco es literal el rótulo «R1», pues el valor original era −9,526. El ajuste de archivo sí favorece AF→G, con χ² bruto 1324,57 frente a 1339,24 para el mejor de 4,4 s. CMO discrimina muy bien contra −9,555 y poco entre las soluciones próximas a −8,6. Publicar ambas ramas y sus predicciones antes de añadir otros datos.

Los mínimos están fuera del ajuste de fotometría, aunque ya se examinaron en R1. El contraste es predictivo retrospectivo. Para la distribución predictiva completa hay que sumar $JCJ^\mathsf{T}$ a la covarianza de los mínimos y tratar por separado cada modo. El ajuste cuadrático ponderado y centrado de los ocho tiempos solos da $p=-9,146\pm3,165$ a partir de $2Q/P$, frente a −11,6 ± 2,2 en la ecuación 2 de Antipin. La regresión con los valores impresos no reproduce esa precisión.

[Wu et al.](https://arxiv.org/pdf/2612.28502#page=3) usan esos ocho más tres mínimos GTC/HiPERCAM de `GTC01-18AGHIP`. El límite de 26 s sobre tiempo de viaje de la luz a dos años no mide $\dot P$. Los tres tiempos individuales no figuran en R2 ni los encontré tabulados en la fuente. [El archivo de GTC](https://gtc.sdc.cab.inta-csic.es/gtc/help/helpHipercam.jsp) remite a contacto para los brutos de HiPERCAM. No envié solicitudes externas. Queda abierta la recuperación de tiempos y el cotejo de noches con el $T_0$ de Burdge para impedir doble cómputo.

### J2029 y la prueba prospectiva

Resolví el ciclo entero $E=f_0u+\dot f u^2/2-\phi_0$ con la raíz continua cerca de la fecha, para cada modo y el mismo $E$. En la tabla se preservan las soluciones selladas. Usé el emplazamiento de Palomar de R2, conversión inversa de tiempo de luz y coordenadas horizontales con Astropy. La diferencia es rival menos principal.

| Ciclo | BJD TDB principal | BJD TDB rival | Diferencia (s) | Desde Palomar |
|---:|---:|---:|---:|---|
| 261057 | 2461771,99428098 | 2461771,99414536 | −11,72 | 2028, fuente a unos −31° |
| 311467 | 2462502,50517228 | 2462502,50490824 | −22,81 | 2030, Sol a unos +6° |
| 275950 | 2461987,81454007 | 2461987,81437033 | −14,67 | 04-08-2028 hacia 07:25 UTC |
| 326325 | 2462717,81820149 | 2462717,81789260 | −26,69 | 04-08-2030 hacia 07:30 UTC |

Los dos ejemplos de enero recuperan la separación declarada. Al afinar ambos óptimos se reduce a −10,65 y −21,00 s. Para los dos ejemplos de agosto calculé altura de la fuente cercana a 72° y del Sol cercana a −39°. Son oportunidades geométricas, con UTC futura aproximada por la extrapolación de orientación terrestre y segundos intercalares. Conviene congelar ambas predicciones baricéntricas, identidad del mínimo, verosimilitud y tolerancia antes de observar. Cubrir al menos ±15 min del centro y varios ciclos con cadencia rápida, base fuera de eclipse y precisión del mínimo del orden de un segundo. Comparar las épocas conjuntamente, incluyendo correlaciones. Una sola separación nominal de 11,7 s frente a ventanas de 5–6 s por modo deja solapamiento.

### Gaia22ayj y el control acretante J0643

**Gaia22ayj.** G va de BJD 2456991,22252 a 2458821,93118 (2019,923). El primer Z es 2458429,04337. La extensión de **3,94 años** es previa al estallido. Solo Z cruza marzo de 2022. El modelo de cuatro armónicos y coeficientes por serie da 454 medidas, +2,722 ± 0,253, √Δ = 9,87 y χ² reducido 18,50. Al dividir en MJD 59641, el 3 de marzo, resultan 347 medidas previas con +1,969 ± 0,546 y √Δ = 3,443, y 107 posteriores con +1,373 ± 4,216. La mejora escalada por salto de fase es 0,451 y por salto más escalón de frecuencia 4,465. El rival con ambos y $p=0$ empeora en **8,04** respecto al modelo suave. Mi reajuste Fourier da +2,72234, +1,949 antes, +1,356 después, mejoras 0,476 y 4,497 y penalización 8,039. Con ambos saltos libres $p$ baja a aproximadamente +1,95. Las 33 PS1 llevan a +2,958 ± 0,219 y χ² reducido 20,11. La variabilidad residual, la cobertura por instrumento y la escasa información posterior limitan la inferencia a la extensión y tendencia óptica.

**J0643.** En Z+G se obtiene +0,2247 ± 0,662 y √Δ = 0,334. Recupero +0,2233 y Δ = 0,11135. En [el ensayo de potencia](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L1727-L1782) hay 150 realizaciones por amplitud, malla 25 × 5 × 3 sin optimización continua, con búsqueda de −5 a +5 frente a −5 a +3 en el perfil principal. Repetí con bloques de 30 días, semilla base +999, residuos del nulo, inyección conservando fase y frecuencia en la mediana Z y el ajuste continuo local de §5. En ambas filas se exige Δ > 9 y signo correcto, con cualquier signo para el nulo.

| Ensayo, detecciones / 150 | −3 | −2 | −1 | 0 | +1 | +2 | +3 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Malla de R2 | 149 | 120 | 29 | 0 | 27 | 131 | 149 |
| Continuo de esta revisión | 144 | 88 | 11 | 0 | 14 | 90 | 138 |

El intervalo central de estimadores bajo el nulo pasa de [−1,25, +1,25] a [−1,421, +1,360]. La potencia empírica continua es **96 % y 92 %** en −3 y +3, con intervalos de Wilson del 95 % de 91,5–98,2 % y 86,5–95,4 %. El 99,3 % describe la malla. No se puede extender el resultado a toda amplitud superior, garantizar potencia mayor del 90 % en ambos signos ni convertir una distribución bajo el nulo en un intervalo de confianza para el parámetro real.

El desfase temprano de −37,65 ± 3,32 s corresponde a 36 PS1 agrupadas con referencia lineal y plantilla condicionada. En ajuste simultáneo vale −33,61 s para el modelo lineal (χ² = 2637,73) y +0,69 s para el cuadrático con $p=-2,68$ (χ² = 2580,07, mejora de 0,10 al añadir el desfase). El origen en un disco sigue abierto. Para el tipo espectral conviene citar la descripción He-sdO y la emisión de He de doble pico de [Stringer et al.](https://arxiv.org/pdf/2303.05523#page=3) y evitar fijar He-sdB sin matiz.

## 7. Interpretación física

### Pendiente y normalización de la ley cuadrupolar

Reconstruí $\mathcal M=(M_1M_2)^{3/5}(M_1+M_2)^{-1/5}$ y la predicción para órbitas circulares y masas puntuales, $\dot P_{\rm GR}=-(192\pi/5)(2\pi T_\odot\mathcal M/P)^{5/3}$, con $\mathcal M$ en masas solares y $T_\odot=GM_\odot/c^3$. Ajusté con intercepto libre $y=\ln|p|-(5/3)\ln\mathcal M_{\rm mod}$ contra $\ln P$. Los pesos son los inversos de $(\sigma_p/p)^2+(5\sigma_{\mathcal M}/3\mathcal M)^2$, despreciando correlaciones y el error mucho menor del período.

| Submuestra anidada | α ± error formal R2 | α con masas sin redondear | z frente a −5/3 | Distancia a 0 en σ formales | χ² / gl |
|---|---:|---:|---:|---:|---:|
| Ocho desprendidas | −1,69725 ± 0,07980 | −1,697299 | −0,383 | 21,27 | 2,038 / 6 |
| Siete, excluida J1539 | −1,83870 ± 0,13707 | −1,838702 | −1,255 | 13,41 | 0,427 / 5 |
| Cinco, excluidas también J0651 y J0533 | −1,83184 ± 0,20894 | −1,831859 | −0,791 | 8,77 | 0,360 / 3 |

La última fila comprende J0722, J2029, J1749, J1901 y J0538. «Sin circularidad» se limita a evitar el uso directo de una derivada previa para fijar las masas. [J1539](https://arxiv.org/pdf/1907.11291#page=27) y [J0533](https://arxiv.org/pdf/1910.11389#page=7) incorporan información de evolución orbital. Excluir también J0651 es conservador. La [caracterización de las cinco](https://arxiv.org/pdf/2009.02567) usa geometría, relaciones masa–radio y otros supuestos compartidos. Faltan las covarianzas entre masas y una función de selección. El logaritmo del módulo prescinde del signo y aproxima con una normal errores asimétricos o multimodales.

Al retirar una de las cinco cada vez obtengo pendientes entre −1,900 y −1,691. Sustituir J2029 por el rival manteniendo los errores da −1,846 y χ² = 1,854 para tres grados de libertad. Si además fijo la **normalización absoluta** de GR y comparo en $p$ lineal con varianzas sumadas, obtengo χ² = 10,795 para ocho y 2,131 para cinco. El χ² muy bajo de la regresión de cinco desaconseja afinar errores mediante su dispersión residual. Los 8,8 errores frente a pendiente plana son condicionales al modelo diagonal y a la selección. Los tres ajustes comparten datos. Solo uno de los cuatro candidatos nuevos alcanza E2. **B · E1 · [POP]** corresponde a consistencia cuantitativa de esta muestra. A requeriría resolver modos, selección y errores compartidos de una relación poblacional reutilizable.

En J0538, $\mathcal M_{\rm eq}=0,36227\,M_\odot$ es la inversión bajo GR. La masa de modelo es $0,3294\pm0,02382\,M_\odot$, que predice $p=-7,3400\pm0,8847$. La diferencia firmada $(-8,6011+7,3400)/\sqrt{0,2042^2+0,8847^2}=-1,389$ se refiere a **derivada**. Las mareas moderadas, el modelo estelar y aceleraciones de terceros siguen degenerados. Mantengo retiradas las afirmaciones de prueba empírica independiente, masas espectroscópicas independientes, mejora universal de 12 o 15,7 veces y anomalía resuelta.

### Cinemática y aceleraciones

Recalculé coordenadas galácticas, $\dot P_{\rm Shk}=P\mu^2d/c$ y la proyección diferencial galáctica $P a_\parallel/c$ con la curva plana adoptada de 236 km/s, $R_0=8,178$ kpc y término vertical de [R2](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L1810-L1838). Con las distancias adoptadas, los máximos absolutos son **0,000359297 respecto a la observación** (J2029, total +10,35 en $10^{-16}$ s/s) y **0,000382811 respecto a GR** (J1749, +8,32). Satisfacen el techo $3,83\times10^{-4}$ con los denominadores especificados. Es un máximo de estimaciones centrales en ocho fuentes. No limita una aceleración orbital de un tercero.

J1749 tiene paralaje corregida −0,725 ± 0,558 mas y exceso de ruido astrométrico 1,020 mas. J1539 tiene 0,869 mas de exceso. En J2029 la distancia adoptada de 2,02 kpc difiere de 0,568 kpc por inversión puntual. Son motivos para comparar distribuciones de distancia y revisar posibles mezclas. La inversión de una paralaje ruidosa es solo una prueba de sensibilidad.

### LISA, cuatro años y dos canales

Seguí la [respuesta media y el ruido de Robson, Cornish y Liu](https://arxiv.org/pdf/1803.01944#page=4), PSD unilateral, promedio de cielo y polarización, respuesta de baja frecuencia 3/10, brazo de 2,5 Gm y confusión a cuatro años. Para $f=2/P$, $A=2(T_\odot\mathcal M)^{5/3}(\pi f)^{2/3}c/d$ y $F_i=(1+\cos^2 i)^2/4+\cos^2 i$, obtengo

$$
h_c=A\sqrt{4 f T F_i},\qquad \rho=\frac{h_c}{\sqrt{f S_n(f)}},\qquad \rho^2=\frac{4 A^2 T F_i}{S_n(f)}.
$$

La PSD incorpora los dos canales. Aplicar otro factor de dos duplicaría su contribución. La tabla da los valores de R2 para la masa equivalente y para la masa de modelo. El recálculo concuerda a unas centésimas en relación señal/ruido.

| Sistema | f (mHz) | $h_c$ equivalente en $10^{-20}$ | ρ equivalente ± error aproximado | ρ de modelo |
|---|---:|---:|---:|---:|
| J0722 | 1,406 | 4,83 | 10,02 ± 0,75 | 9,87 |
| J2029 | 1,597 | 2,08 | 5,91 ± 0,54 | 5,84 |
| J1749 | 1,261 | 2,54 | 4,17 ± 0,73 | 3,80 |
| J1901 | 0,821 | 2,92 | 2,46 ± 0,33 | 2,47 |
| J0538 | 2,308 | 15,36 | 110,75 ± 9,34 | 94,52 |
| J1539 | 4,822 | 8,65 | 100,24 ± 6,10 | 92,46 |
| J0651 | 2,614 | 11,01 | 97,87 ± 12,70 | 83,41 |
| J0533 | 1,621 | 3,63 | 10,73 ± 3,73 | 9,08 |

R2 suma en cuadratura los términos relativos de distancia, masa equivalente simetrizada multiplicada por 5/3 y cambio de $\sqrt{F_i}$ al restar **un grado** a todas las inclinaciones. Es una sensibilidad ilustrativa. Faltan distribuciones individuales y covarianzas de masa, distancia e inclinación. Para J2029 cambiar solamente a 0,568 kpc eleva ρ a unos 21. El cálculo es una previsión de sensibilidad media. La masa equivalente reutiliza el decaimiento y varios sistemas quedan en régimen de señal débil.

## 8. Reproducción en frío y semántica

### Integridad y ejecución

Comparé inventarios y SHA-256 independientes antes y después, con rutas relativas y lectura de bytes. El [manifiesto R1](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2/SHA256SUMS.txt) mantiene **`e1256f92cad5c3a23e644715d337fa0942de427225423ad02796aaa8ed5e427f`**. Sus 39 entradas coinciden. Al comenzar ya existía `__pycache__/reproduce_all.cpython-312.pyc` fuera de manifiesto. Dejé idénticos los **41/41 archivos** presentes, incluido ese fichero y el manifiesto. Esto documenta el estado observado, sin atribuir el origen del adicional. El suplemento R1 pasó la comprobación ZIP de 195 entradas, SHA-256 `f58e88e449011fe3f5b0894a321eb7683acd81e83837df6ab1984ed40aee5abc`.

El [manifiesto R2](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/SHA256SUMS.txt) tiene SHA-256 **`66c37c2afd67afdf20ccb4a88aa97252c26e13b842564f5c5dc3e0356417bfde`**. Copié desde cero a `%TEMP%\astra43_r2_44753c25b6\replay`, Windows, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8 y Pillow 12.0.0. Ejecuté desde esa copia, con captura separada de salida y errores, en este orden.

```text
python -B -W error::RuntimeWarning -W error::DeprecationWarning reproduce_all.py
python -B verify_bundle.py --verify-sums
```

| Proceso | Segundos | Código | Avisos | stderr | Paridad |
|---|---:|---:|---:|---:|---|
| Regeneración | 428,445 | 0 | 0 | 0 B | 55/55 y manifiesto |
| Verificación | 1,983 | 0 | 0 | 0 B | 55/55 y manifiesto |

```text
VERIFY_BUNDLE_R2_OK | targets=10 | verdicts=9 | counterfactuals=12/12 | figures=4/4 | manifest_files=55
```

La copia y R2 original terminaron con los mismos 56/56 archivos de partida. El resultado demuestra reproducibilidad de los productos generados en este entorno. Los documentos narrativos, las consultas externas y la validación ERFA precomputada permanecen como entradas estáticas. Los avisos de extrapolación terrestre de las ventanas futuras corresponden a un cálculo astrométrico separado.

**Estado de la copia temporal.** La revisión automática de permisos rechazó por política el borrado recursivo del directorio de trabajo R2 antes de ejecutar el comando. No indicó una causa más específica. Verifiqué después que permanece en `C:\Users\djime\AppData\Local\Temp\astra43_r2_44753c25b6`, con 298 archivos y 31 773 764 bytes. La copia de reproducción está en `replay`, con 56 archivos y 8 605 647 bytes. Los originales conservan sus huellas.

### Clasificador

El [verificador](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/verify_bundle.py) y `classify_scale_v1` emplean el punto medio U+00B7 y el vocabulario de la escala. Los nueve dictámenes coinciden. El caso base CF0 y los **12 contrastes** CF1–CF10, CF11a y CF11b pasan. Cubren fallo de referencia, límite del nulo alto, modo rival, tensión con GR, signo de una candidata y de J0538, mal ajuste CMO, pendiente plana imprecisa, tiempo externo discrepante, rival con salto y potencia alta o baja de J0643, incluida la posibilidad de desfase PS1 cero.

Comprobé además el orden de madurez en una cuadrícula de condiciones científicas favorables crecientes. Varié por familia el signo esperado, controles, contraste, número de archivos, tensión, rival, potencia, errores de reloj y tiempos externos, incluyendo los entornos de Δ = 4 y límite del nulo 0,02. En 3456 combinaciones de las nuevas DWD, 10 368 de J0538, 32 de población, 128 de infraestructura, 128 de Gaia22ayj y 12 de J0643 hubo **0 descensos de madurez en 77 028 transiciones vecinas** de 14 124 combinaciones. Los empates son normales en una escala discreta. Solo se emiten E1 y E2 en estas familias. El orden ordinal de los cuatro grados está bien definido.

El clasificador acepta como válidas las magnitudes de entrada. No comprueba que la simulación reproduzca el estimador principal, que la cobertura sea efectiva o que la matriz temporal sea estable. Usa potencia media de los dos signos en J0643, indicadores de compatibilidad y distancia a cero en población y una propagación para J1749. Exigir el peor signo con su incertidumbre cuando se alegue poder bilateral y separar los dictámenes de detección y mecanismo. Los doce contrastes resuelven los fallos lógicos puntuales de R1 dentro de ese alcance.

## 9. Figuras, tablas y relato

Examiné los cuatro PNG en **24 recortes a 1:1**, sin remuestreo, y cotejé títulos, leyendas, datos de las curvas y código. Los tres primeros miden 4380 × 2520 píxeles y el cuarto 4140 × 2820. Metadatos de 299,9994 ppp, equivalentes a 300 ppp. Los cuatro se regeneran byte a byte. Desaparecen las leyendas de mejora multiplicativa y anomalía resuelta. Las menciones correspondientes del texto quedan como retractación. **La paridad científica completa entre JSON, figuras y prosa sigue pendiente.**

| Figura | Lo que comprobé a tamaño nativo | Cambio necesario |
|---|---|---|
| [1. Curvas plegadas](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/figures/fig1_multifacility_eclipses.png) | J1901 incorpora +84 G. Se distinguen las series. La línea representa la plantilla de zg con 30 s. En J0722 el mínimo más profundo puede quedar a fase 0,5. | Identificar la plantilla y la respuesta dibujada frente a las demás bandas. Distinguir el origen Fourier de una conjunción. La numeración de candidatos no establece prioridad. |
| [2. O−C](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/figures/fig2_15yr_oc_parabolas.png) | Se ven bandas, rival J2029 y estrellas de CMO. La leyenda de J2029 da 1,9 por formato a un decimal, invade PS1 temprano y la rama sale del marco. Varios mínimos 2024–25 se superponen. | Rehacer las bandas según §4. Usar 1,95 y ampliar el marco. [La curva de 4,4 s](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L2456-L2481) se hace coincidir con la primaria cerca de 2021,5, con traslación de unos 3,43 s. Mostrar el origen absoluto o declarar la traslación y añadir un panel de residuos. Los puntos O−C agrupados se obtienen cerca del modelo y comparten su asignación de ciclo. |
| [3. Perfiles, relojes y calibración](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/figures/fig3_profile_clock_nulls.png) | Están las **cinco** barras TCB, incluida J1539, y dos PS1. Los perfiles trazan nodos y se limitan a 48 o 55. Las inyecciones J0722 y J2029 casi coinciden. | Mostrar las raíces y los perfiles por modo. Corregir las barras de inyección y la etiqueta de ajuste idéntico. Indicar que los arcos difieren. |
| [4. Población y LISA](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/figures/fig4_gr_population_and_lisa.png) | La pendiente se muestra normalizada por masa. La curva LISA sí cabe en 0,58–8,2 mHz, mínimo aproximado $8,525\times10^{-22}$ por encima del límite $7\times10^{-22}$. La leyenda tapa parte del valle. | Mover la leyenda, tomar el fin de G para Gaia22ayj de las épocas reales (2019,923 frente a 2019,95 fijo) y asociar −38 s al modelo concreto de PS1 en J0643. |

**Ejemplo de error gráfico verificable.** Para J1901 el JSON contiene percentiles 16/50/84 de −1,7411 / −1,4851 / −1,2809. [El cálculo](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L1127-L1134) resta los percentiles al valor inyectado −1,1993 y trunca errores negativos. [El trazado](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v2/reproduce_all.py#L2612-L2623) aplica después −0,5418/+0,0000 a la mediana. Se dibuja **[−2,0269, −1,4851]**. Para representar los percentiles correctos hay que usar −0,2560/+0,2042 alrededor de la mediana. La misma distinción afecta a la columna de anchura empírica de la tabla 4b.

## 10. Cierre del pliego R1 y condiciones de certificación

| Sección de R1 | Estado en R2 | Evidencia y trabajo restante |
|---|---|---|
| §1 Alcance de las nueve afirmaciones | Delimitado | Grados de §1 para predicciones y mediciones condicionadas. Reservar la precisión total y la causalidad. |
| §2 Prioridad y referencias | Parcial | Diferencia viva de SkyDex revisada. ADS incompleto y atribución de la referencia J0651 por corregir. |
| §3 Datos y tiempo | Parcial | 84 G, 50 y 33 PS1, AF→G, OBMT y relojes comprobados. Faltan trazabilidad PS1, denominadores finales y validación ERFA vinculada al ajuste final. |
| §4 Cronometraje | Abierto, decisivo | Raíces continuas y rival J2029 recuperados. Fallan la estabilidad de la covarianza y algunas comparaciones de exposición. Faltan perfiles por modo con geometría propagada. |
| §5 Calibración | Abierto, decisivo | Las simulaciones locales apoyan curvatura. Falta igualdad del procedimiento completo y cobertura tras selección. |
| §6 Predicciones y controles | Parcial | CMO, cinco épocas y rival de Gaia22ayj comprobados. Publicar rival de 4,4 s, aclarar CHIMERA, obtener tiempos GTC y corregir potencia de J0643. |
| §7 Física | Parcial | Cierran aritmética de las pendientes, techo cinemático, normalización LISA y retirada de interpretaciones excesivas. Falta propagación conjunta y selección para ampliar el alcance. |
| §8 Replay y escala | Cerrado en el alcance ensayado | 55/55, 12/12, orden de madurez y estados de archivos comprobados. La validez de las entradas requiere arbitraje. |
| §9 Presentación | Abierto | Cuatro figuras reproducibles. Corregir bandas, barras, orígenes, leyendas y tablas estáticas. |
| §10 Condiciones acumulativas | Pendiente | Los cinco bloques de R1 no se han cerrado simultáneamente. |

**Criterios de aceptación para el siguiente paquete, por responsable y en orden de dependencia**

1. **Datos y reloj.** El responsable de archivo debe reconciliar identificadores, asociaciones y descartes hasta las 15 018 filas, versionar el cálculo ERFA sobre los vectores finales y precisar los dos umbrales de §3. Conservar los dos paquetes previos.
2. **Cronometraje.** El equipo de ajuste debe publicar por modo y banda los perfiles, geometría, origen de cada eclipse y covarianzas invariantes al cambio de unidades. Reproducir ambos modos antiguos de J0538, documentar la obtención o indisponibilidad de los tres tiempos GTC, y vincular J1749 a un tiempo observado o retirar su uso como validación externa. Conservar el contraste de CMO como retrospectivo.
3. **Calibración.** El responsable estadístico debe pasar los datos reales como réplica cero por la misma rutina de cada simulación y verificar que se recuperan modo, $p$, óptimo nulo y Δ dentro de la precisión numérica. Rehacer selección, bloqueo, barrido de ciclos, reajuste y promoción cuando se calibren. Invertir el perfil de cada réplica en ambos modos. Publicar las recuperaciones por signo, incertidumbre binomial y sensibilidad a bloques, omisiones y profundidad.
4. **Física.** Mantener la lectura de consistencia. Corregir el origen de la referencia de J0651 y separar masas de modelo de equivalentes GR. Para pronósticos con incertidumbres físicas, propagar distribuciones individuales de distancia, masa e inclinación. En su defecto, rotular el cambio de inclinación como sensibilidad unilateral de un grado.
5. **Presentación y grado.** Generar tablas y figuras de la misma salida, cotejar cuantiles y tiempos, y congelar en una nueva versión los ciclos observables de §6, intervalos por modo y criterio de discriminación antes de confrontarlos con nuevos datos. Repetir el replay en frío y el arbitraje científico.

**Conclusión editorial.** Hay base para publicar un trabajo de cronometraje óptico multiarchivo con respuesta de Gaia validada y predicciones contrastables. El paquete actual subestima la incertidumbre temporal y atribuye a sus simulaciones un alcance superior al demostrado. Recomiendo revisión mayor. La consistencia de población permanece en B · E1 · [POP] y el método de relojes en A · E2 · [INFRA].

## Apéndice de reproducibilidad del árbitro

La primera prueba permite reproducir las raíces, la inversión de la covarianza, el contraste CMO por modo, las simulaciones continuas y la potencia de J0643. La segunda reproduce las omisiones completas de PS1 en J2029 y la sensibilidad a las anchuras. Las dos usan los datos de R2. El perfil usa su función de χ² para aislar los efectos numéricos. La simulación tiene su propio modelo integrado, jacobiano y optimizador. En todos los casos los índices 0–9 siguen el orden de la tabla de §3.

<details>
<summary>Programa de verificación local en Python y lectura de la salida</summary>

Guardar el primer bloque en un directorio de trabajo separado como `comprobar.py` y pasar como único argumento la ruta de una copia íntegra de `bundle_p2_v2`, con `python -B comprobar.py RUTA_COPIA`. Los ensayos propios utilizaron un hilo para BLAS y OpenMP. El programa solo lee esa copia. El SHA-256 del primer bloque en UTF-8 con saltos LF y un salto final es `48c1a49ac714444a0091537f150b6c8aa3dd48f55cb71e431d6e6dc7ec2b80f7`.

- `P` muestra centro, raíces, contrastes en los límites originales, mejora y contraste con el nulo. `cov` muestra las desviaciones de frecuencia reescalada, fase en segundos, derivada reescalada y tiempos 2028/2030 para la matriz publicada, la inversión reescalada y los dos pasos reducidos.
- `4.4 s` identifica la separación interna del modo, $p$, ambos χ² CMO, desfase, residuo HiPERCAM y los ocho residuos. `time` da en sucesión la predicción sellada y la refinada.
- `N` identifica excedencias y percentil 95/máximo del contraste nulo. `I` y `rivalI` dan el número cubierto sobre cien, los percentiles 16/50/84 y un recuento al otro lado de −3,45 que solo se interpreta para J2029. `power` da amplitud, recuperaciones sobre 150 y percentiles 2,5/50/97,5 del estimador.

```python
import json, sys, math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize, least_squares, brentq
rep = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(rep))
import reproduce_all as b

def read(n):
    return json.loads((rep / n).read_text(encoding='utf-8'))
cat = read('data/targets_catalog.json')
ts = read('results_summary.json')['targets']
ren = read('data/gaia_dr4_error_renorm.json')
ext = read('data/external_timings.json')

def init(i):
    tm = cat[i]
    k = tm['key']
    r = ts[k]['full']
    P = tm['P_cat_s'] / 86400
    t = r['tref_bjd']
    Z = b.load_ztf_datasets(tm)
    G = b.load_dr4_dataset(tm, ren)[0]
    S = b.load_ps1_datasets(tm)
    zm = np.median(np.concatenate([d['t'] for d in Z]))
    m = tm['mode']
    ff, pp, gm = b.lock_ztf_template(Z, P, t, m, tm['pd_init_e12'] * 1e-12)
    return (tm, k, r, P, t, Z, G, S, zm, m, ff, pp, gm)

def par(r):
    return np.array([r['f0_d'], r['ph0'], r['pd_e12']])

def calc(dset, P, t, gm, m, r):
    f0, ph0, orig = par(r)
    B = 86400 / f0
    v = np.array([1e-06, 1 / B, 1.0])
    ds = b.prep_datasets(dset, t)

    def chi(x):
        f, h, p = np.array([f0, ph0, 0]) + x * v
        return b.eval_chi2(ds, f, -p * 1e-12 / P ** 2, h, gm, m)

    def fit(seed=None, p=None, tol=2e-08):
        x = np.array([0.0, 0.0, orig]) if seed is None else np.array(seed, float).copy()
        fix = p is not None
        if fix:
            x[2] = p
        j = ([0, 1] if m == 'eclipse' else [0]) + ([] if fix else [2])

        def ev(q):
            x[j] = q
            return chi(x)
        opt = minimize(ev, x[j], method='Powell', options={'ftol': tol * 0.01, 'xtol': tol, 'maxiter': 80})
        ev(opt.x)
        return (x.copy(), opt.fun)
    return (chi, fit)

def fromr(r, x):
    return dict(f0_d=r['f0_d'] + x[0] * 1e-06, ph0=r['ph0'] + x[1] * r['f0_d'] / 86400, pd_e12=x[2])

def cmocheck(vals, P, t):
    f, h, p = par(vals)
    fn = lambda u: ((f * (u - t) - 0.5 * p * 1e-12 * ((u - t) / P) ** 2 - h + 0.5) % 1 - 0.5) * 86400 / f
    li = ext['j0538_cmo2025_minima']['minima']
    v = np.array([fn(l['bjd_tdb']) for l in li])
    err = np.array([l['err_days'] * 86400 for l in li])
    sh = np.average(v, weights=err ** (-2))
    hip = fn(2458734.73560684)
    return np.round([p, ((v / err) ** 2).sum(), (((v - sh) / err) ** 2).sum(), sh, hip, *v], 5)

def diagnose():
    for i in range(10):
        tm, k, r, P, t, Z, G, S, zm, m, ff, pp, gm = init(i)
        dss = Z + G + (S if i != 8 else [])
        chi, fit = calc(dss, P, t, gm, m, r)
        xb, cb = fit()
        s = max(cb / r['dof'], 1.0)
        s0 = max(r['chi2_min'] / r['dof'], 1.0)
        seed = [(r['f0_zero_d'] - r['f0_d']) * 1000000.0, (r['ph0_zero'] - r['ph0']) * r['P_s_fit'], 0]
        xz, cz = fit(seed, 0)

        def D(p):
            return (fit(xb, p, 2e-06)[1] - cb) / s
        ends = []
        ds = []
        for sign, wd in [(-1, r['sig_lo_e12']), (1, r['sig_hi_e12'])]:
            ed = r['pd_e12'] + sign * wd
            ds.append(D(ed))
            wd2 = wd * 1.05
            while D(xb[2] + sign * wd2) < 1:
                wd2 *= 1.08
            ends.append(brentq(lambda p: D(p) - 1, xb[2], xb[2] + sign * wd2, xtol=1e-06))
        print('P', i, 'origin', r['pd_e12'], 'better and new root +/- Dold', np.round([xb[2], *ends, *ds, (r['chi2_min'] - cb) / s, math.sqrt(max((cz - cb) / s, 0))], 5), flush=True)
        if i in (0, 1, 2, 3, 4, 5, 6, 9):
            B = r['P_s_fit']
            T = np.ptp(np.concatenate([d['t'] for d in dss]))
            sc = np.diag([1e-06, 1 / B, 1e-12])
            C0 = np.array(r['cov_3x3_f0_ph0_pd'])
            h = np.array([0.002 / T * 1000000.0, 0.0002 * B, max(0.15 * r['sig_sym_e12'], 0.015)])

            def curv(ctr, step, scale, chi):
                e = np.diag(step)
                C = chi(ctr)
                HH = np.zeros((3, 3))
                for j in range(3):
                    HH[j, j] = chi(ctr + e[j]) + chi(ctr - e[j]) - 2 * C
                    for l in range(j):
                        HH[j, l] = HH[l, j] = (chi(ctr + e[j] + e[l]) - chi(ctr + e[j] - e[l]) - chi(ctr - e[j] + e[l]) + chi(ctr - e[j] - e[l])) / 4
                return 2 * scale * e @ np.linalg.inv(HH) @ e
            c0 = np.linalg.inv(sc) @ C0 @ np.linalg.inv(sc)

            def report(c):
                out = list(np.sqrt(np.diag(c)))
                for y in [2028, 2030]:
                    u = 2451545 + (y - 2000) * 365.25 - t
                    g = np.array([-u * B * 1e-06, 1, 0.5 * (u / P) ** 2 * 1e-12 * B])
                    out.append(np.sqrt(g @ c @ g))
                return np.round(out, 5).tolist()
            print('cov', i, report(c0), report(curv([0, 0, r['pd_e12']], h, s0, chi)), report(curv(xb, h * 0.1, s, chi)), report(curv(xb, h * 0.05, s, chi)), flush=True)
            if i == 4:
                print('cmo', cmocheck(r, P, t), cmocheck(fromr(r, xb), P, t))
            for rival in r['rival_modes'][:1]:
                xi = [(rival['f0_d'] - r['f0_d']) * 1000000.0, (rival['ph0'] - r['ph0']) * B, rival['pd_e12']]
                xr, cr = fit(xi)
                print('rival', i, rival['pd_e12'], (chi(np.array(xi)) - chi(np.array([0, 0, r['pd_e12']]))) / s0, xr, (cr - cb) / s, report(curv(xr, h * 0.1, s, chi)))
                for y in [2028, 2030]:
                    u = 2451545 + (y - 2000) * 365.25 - t

                    def tim(v):
                        f, h1, p = par(v)
                        fd = -p * 1e-12 / P ** 2
                        E = round(f * u + 0.5 * fd * u * u - h1)
                        return (E, 2 * (E + h1) / (f + np.sqrt(f * f + 2 * fd * (E + h1))))
                    for v, w in [(r, rival), (fromr(r, xb), fromr(r, xr))]:
                        (E, ub), (Er, ur) = (tim(v), tim(w))
                        print('time', i, y, E, Er, round(t + ub, 8), round(t + ur, 8), round((ur - ub) * 86400, 4))
        if i == 4:
            gg = b.load_dr4_dataset(tm, ren, mode_dr4='fov_4p4s')[0]
            fd = -tm['pd_init_e12'] * 1e-12 / P ** 2 if abs(tm['pd_init_e12']) > 5 else 0.0
            old = b.profile_pdot_continuous(Z + gg + S, P, t, zm, ff, pp, fd, gm, m, tm['pd_search_lo'], tm['pd_search_hi'], n_coarse=37, n_fine=33, compute_cov_and_aliases=True)
            for w in [old] + old['rival_modes'][:1]:
                print('4.4 s', w.get('dchi2', 0), cmocheck(w, P, t))

def prep(d, tm, r, gm):
    P = tm['P_cat_s']
    B = 86400 / r['f0_d']
    af = 'ccd_t' in d
    dt = d['ccd_t' if af else 't'] - r['tref_bjd']
    bjd = dt * 86400
    off = (dt * r['f0_d'] - r['ph0']) % 1
    A = np.array([dt * 1e-06, -np.ones_like(dt) / B, -5e-13 * (bjd / P) ** 2]).T
    w = d['w_exp_ccd' if af else 'w_exp']
    e = d['ye']
    sig = 1 / e
    s = np.sinc(w)
    s2 = np.sinc(2 * w)
    n = len(e)
    if af:
        idx, ww = (d['ccd_idx'], d['ccd_w'])

    def eclipse(x, a, b):
        a, b = (a / 2, b / 2)

        def F(v):
            u = np.minimum(abs(v), a)
            z = np.maximum(u - b, 0)
            return (np.copysign(u - z * z / (2 * (a - b)), v), 1 - z / (a - b))
        va, da = F(x - w * 0.5)
        vb, db = F(x + w * 0.5)
        return ((va - vb) / w, (da - db) / w)

    def evald(x, y):
        t = off + A @ x
        z = t - np.rint(t)
        v = 2 * np.pi * z
        d1, j1 = eclipse(z, *gm[:2])
        d2, j2 = eclipse(z - np.copysign(0.5, z), *gm[2:])
        si = s * np.sin(v)
        co = s * np.cos(v)
        c2 = s2 * np.cos(2 * v)
        X = np.column_stack([np.ones_like(t), d1, d2, co, c2, si])
        J = np.column_stack([np.zeros_like(t), j1, j2, -2 * np.pi * si, -4 * np.pi * s2 * np.sin(2 * v), 2 * np.pi * co])
        if af:

            def sumaf(q):
                return np.array([np.bincount(idx, weights=ww * col, minlength=n) for col in q.T]).T
            X = sumaf(X)
            Ja = [sumaf(J * col[:, None]) for col in A.T]
        X = X * sig[:, None]
        M = X.T @ X + np.eye(6) * 1e-09
        bet = np.linalg.solve(M, X.T @ (y * sig))
        res = X @ bet - y * sig
        if af:
            W = np.column_stack([q @ bet for q in Ja])
            aux = np.column_stack([q.T @ (res * sig) for q in Ja])
        else:
            W = A * (J @ bet)[:, None]
            aux = J.T @ (A * (res * sig)[:, None])
        W *= sig[:, None]
        return (res, W - X @ np.linalg.solve(M, X.T @ W + aux), bet, X * e[:, None])
    return evald

def run(i, L=30):
    tm, k, r, P, t, Z, G, S, zm, m, ff, pp, gm = init(i)
    ctrl = i == 9
    if ctrl:
        r = ts[k]['ztf_dr4']
    ds = Z + G + ([] if ctrl else S)
    Y = [d['y'] for d in ds]
    B = r['P_s_fit']
    xx = np.array([0.0, 0.0, r['pd_e12']])
    x0 = np.array([(r['f0_zero_d'] - r['f0_d']) * 1000000.0, (r['ph0_zero'] - r['ph0']) * B, 0.0])
    fn = [prep(d, tm, r, gm) for d in ds]
    nu = r['dof']

    def calc(x, ys):
        return [f(x, y) for f, y in zip(fn, ys)]

    def solve(ys, start, p=None):
        nf = 3 if p is None else 2

        def fun(v):
            vs = v if nf == 3 else np.r_[v, p]
            fr = calc(vs, ys)
            fun.j = np.vstack([q[1] for q in fr])[:, :nf]
            return np.hstack([q[0] for q in fr])
        a1 = least_squares(fun, start[:nf], jac=lambda v: fun.j, ftol=1e-09, xtol=1e-08, gtol=1e-08, x_scale='jac', max_nfev=42)
        return (2 * a1.cost, a1.x if nf == 3 else np.r_[a1.x, p])
    cand = [xx, x0]
    if i == 1:
        w = r['rival_modes'][0]
        cand.append(np.array([(w['f0_d'] - r['f0_d']) * 1000000.0, (w['ph0'] - r['ph0']) * B, w['pd_e12']]))

    def stat(ys, p=None):
        c0, z0 = solve(ys, x0, 0.0)
        c1, z1 = min([solve(ys, x) for x in cand] + [(c0, z0)], key=lambda x: x[0])
        sc = max(1, c1 / nu)
        out = [(c0 - c1) / sc, z1[2], c1, c0]
        if p is not None:
            out.append((solve(ys, z1, p)[0] - c1) / sc)
        return out
    obs = stat(Y)
    print('obs', i, np.round(obs, 6), [r['pd_e12'], r['chi2_min'], r['chi2_zero']], flush=True)
    assert abs(sum((np.dot(z1[0], z1[0]) for z1 in calc(xx, Y))) - r['chi2_min']) < 0.01

    def make(x):
        return [q[3] @ q[2] for q in calc(x, Y)]
    zero = make(x0)
    alt = make(xx)
    rng = np.random.default_rng(b.MC_BASE_SEED + (999 if ctrl else i * 101))

    def generate(base, nt, re, block=L):
        mock = []
        for d, y, ym, yr in zip(ds, Y, base, re):
            ids = np.floor((d['t'] - d['t'].min()) / block)
            u, ind = np.unique(ids, return_inverse=True)
            signs = rng.choice(np.array([-1.0, 1.0]), size=(len(u), nt))[ind]
            mock.append(ym[:, None] + signs * (y - yr)[:, None])
        return [[arr[:, j] for arr in mock] for j in range(nt)]
    if ctrl:
        for p in range(-3, 4):
            x = x0.copy()
            x[2] = p
            x[0] += p * 1e-06 / P ** 2 * (zm - t)
            x[1] += B * 0.5 * p * 1e-12 / P ** 2 * (zm - t) ** 2
            base = [q[3] @ q0[2] for q, q0 in zip(calc(x, Y), calc(x0, Y))]
            arr = np.array([stat(yy) for yy in generate(base, 150, zero)])
            print('power', p, np.sum((arr[:, 0] > 9) & ((p * arr[:, 1] > 0) | (p == 0))), np.round(np.percentile(arr[:, 1], [2.5, 50, 97.5]), 4), flush=True)
    else:
        nl = generate(zero, 300 if L == 30 else 100, alt)
        il = generate(alt, 100, alt)
        arr = np.array([stat(yy) for yy in nl])
        print('N', i, sum(arr[:, 0] >= obs[0]), np.round(np.percentile(arr[:, 0], [95, 100]), 3), flush=True)
        inj = np.array([stat(yy, xx[2]) for yy in il])
        print('I', i, int((inj[:, 4] <= 1).sum()), np.round(np.percentile(inj[:, 1], [16, 50, 84]), 4), int((inj[:, 1] < -3.45).sum()), flush=True)
        if i == 1:
            rr = np.array([stat(yy, cand[-1][2]) for yy in generate(make(cand[-1]), 100, alt)])
            print('rivalI', int((rr[:, 4] <= 1).sum()), np.round(np.percentile(rr[:, 1], [16, 50, 84]), 4), int((rr[:, 1] > -3.45).sum()), flush=True)
diagnose()
for i in [9, 0, 4, 1, 2, 3]:
    run(i)
for L in (7, 90):
    print('block', L)
    for i in [0, 4, 2]:
        run(i, L)
```

El siguiente bloque se puede ejecutar a continuación o con las definiciones anteriores hasta la primera llamada a `diagnose()`. Las líneas `out` identifican las tres omisiones de PS1 de mayor influencia en cada rama por cambio absoluto, índice, época, flujo, derivada y χ² restante.

```python
for i in [0, 1, 2, 3, 4]:
    tm, k, r, P, t, Z, G, S, zm, m, ff, pp, gm = init(i)
    za = b.prep_datasets(Z + G + S, t)
    B = 86400 / r['f0_d']

    def val(x):
        f, h, p = np.array([r['f0_d'], r['ph0'], 0]) + x[:3] * [1e-06, 1 / B, 1.0]
        return b.eval_chi2(za, f, -p * 1e-12 / P ** 2, h, tuple(x[3:] * 0.001 + gm), m)

    def lim(x):
        a, b1, c, d = x[3:] * 0.001 + gm
        return np.array([a - 0.018, b1, c - 0.018, d, a - b1 - 0.004, c - d - 0.004, 0.25 - a, 0.25 - c]) * 1000
    for seed in [r] + (r['rival_modes'][:1] if i == 1 else []):
        x = np.array([(seed['f0_d'] - r['f0_d']) * 1000000.0, (seed['ph0'] - r['ph0']) * B, seed['pd_e12'], 0, 0, 0, 0])
        sol = minimize(val, x, method='SLSQP', constraints={'type': 'ineq', 'fun': lim}, options={'eps': 0.0001, 'ftol': 1e-08, 'maxiter': 600})
        xx = sol.x
        print(i, seed['pd_e12'], round(sol.fun, 3), sol.success, xx[2], min(lim(xx)), flush=True)
        print('sol', xx, 'geometry', xx[3:] * 0.001 + gm)
        if i == 4:
            print('geomCMO', cmocheck(fromr(r, xx), P, t))
        if i == 1:
            out = []
            ss = S[0]
            for j in range(len(ss['t'])):
                pos = np.arange(len(ss['t'])) != j
                sub = {key: q[pos] if isinstance(q, np.ndarray) else [z[pos] for z in q] if key == 'sc' else q for key, q in ss.items()}
                chi, fit = calc(Z + G + [sub], P, t, gm, m, r)
                xp, cc = fit(x[:3])
                out.append((abs(xp[2] - x[2]), j, ss['t'][j], ss['y'][j], xp[2], cc))
            print('out', sorted(out, reverse=True)[:3])
```

</details>
