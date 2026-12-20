VERDICT: ASTRA_NEEDS_FIX | Consistencia cuadrupolar GR (8/5 DWDs LISA): B · E1 · [POP] | ZTF J0722-1839 (dP/dt): A · E2 · [PHYS] | ZTF J0538+1953 (9-CCD AF->G y CMO 2025): A · E2 · [PHYS] | ZTF J2029+1534 (dP/dt): A · E1 · [PHYS] | ZTF J1901+5309 (+84 G, dP/dt): A · E1 · [PHYS] | ZTF J1749+0924 (dP/dt): B · E1 · [PHYS] | Estándar relojes y 9-CCD AF->G (DR4+PS1+ZTF): A · E2 · [INFRA] | Gaia22ayj (pre-estallido DR4): A · E2 · [OBJ] | ZTF J0643+0318 (control acretante): B · E2 · [NULL]

# Arbitraje científico independiente R3 · Wave 8, frente 43

**20 de diciembre de 2026 · Revisión dirigida antes de certificar P2.** Conservo los nueve grados de R2. El paquete reproduce las incertidumbres principales, corrige la calibración local y presenta con franqueza la comparación retrospectiva de J0538 en la tabla 3b. **No se cumple el cierre del 100 %** solicitado en [R2 §10](ASTRA_AUDIT_LISA_DWD_GW_DECAY_R2.md#L375-L381).

Dos resultados bastan para decidir. En una rama AF→G muy desfavorecida de J0538 se publica una covarianza que falla la prueba de paso en **82,08 %**. En la figura 2 se representan dos de las cuatro soluciones CMO y quedan barras de error fuera del recuadro. Los dos problemas admiten corrección localizada. Ambas pruebas dejan en pie la efeméride principal de J0538 y la curvatura de J0722.

Contrasté el [informe de los autores](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/REPORT.md), el [anexo de cierre](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/RED_TEAM_AUDIT.md), los [resultados](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/results_summary.json) y el [cálculo](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py) con los datos, el suplemento R1, la bibliografía y reajustes en copias separadas. Empleo $p=\dot P/(10^{-12}\,\mathrm{s\,s^{-1}})$, con $p<0$ para acortamiento. Z, G y PS1 designan ZTF DR24, Gaia DR4 y Pan-STARRS1 DR2. Las ocho binarias desprendidas cubren 14,44–16,21 años.

## 1. Alcance de las nueve afirmaciones

Aplico la [escala v1.0](../../DISCOVERY_CLASSIFICATION_SCALE.md). La clase mide impacto y la madurez sigue E1 < E2 < E3 < E4. Reservo E3 para verificación externa de la misma afirmación y E4 para confirmación física decisiva. Los archivos compartidos, la recalibración interna y los mínimos ya examinados en R1 limitan el alcance.

| Afirmación que sostienen los datos | Grado | Límite decisivo |
|---|---|---|
| Consistencia de la pendiente en cinco sistemas, con ocho como contexto | B · E1 · [POP] | Muestra dirigida, masas de modelo y solo una de las cuatro nuevas candidatas en E2. |
| J0722, curvatura óptica de $p=-2{,}917$ | A · E2 · [PHYS] | Se mantiene en Z+G. Persiste la ambigüedad de medio período al nombrar el mínimo. |
| J0538, respuesta AF→G y predicción retrospectiva con $p=-8{,}607$ | A · E2 · [PHYS] | CMO también admite el mínimo secundario de 4,4 s. |
| J2029, dos efemérides contrastables | A · E1 · [PHYS] | Δ = 1,933 y sensibilidad a PS1. |
| J1901, 84 G recuperados y $p=-1{,}203$ | A · E1 · [PHYS] | √Δ baja de 9,24 a 2,64 al retirar PS1. |
| J1749, indicio de $p<0$ | B · E1 · [PHYS] | √Δ = 4,53 y desplazamiento al liberar la geometría. |
| Relojes y respuesta AF→G en las diez fuentes | A · E2 · [INFRA] | Método reutilizable. Falta demostrar un cambio de práctica compartida para S. |
| Gaia22ayj, extensión previa al estallido y tendencia positiva | A · E2 · [OBJ] | Objeto conocido. La continuidad del pulso a través del estallido sigue abierta. |
| J0643, ausencia de detección en Z+G | B · E2 · [NULL] | Potencia condicionada a la plantilla y las amplitudes ensayadas. |

## 2. Prioridad y referencias

**Gate V0 provisional, 20-12-2026, 16:10–16:11 UTC.** Actualicé el [corte depositado](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/data/gate_v0_live.json) hasta [`main` en 69d881bb0a02](https://github.com/macrogrants/skydex/tree/69d881bb0a022962e6f8183f9a4fb5058e8e916c), con 137 rutas modificadas respecto a `9c08f86e6382`. Cotejé los títulos, descripciones y árboles de las [14 solicitudes abiertas](https://github.com/macrogrants/skydex/pulls?q=is%3Apr+is%3Aopen) 2176, 2304, 2376, 2407, 2482, 2510, 2585, 2589, 2592, 2593, 2594, 2596, 2649 y 2650. Sobre 24 135 contenidos únicos busqué alias, nombres abreviados, pares de coordenadas en los nombres e identificadores Gaia y PS1 en rutas y texto, incluido el extraíble de 13 PDF.

**Cero mediciones previas de $\dot P$ localizadas** para J0722, J2029, J1749 y J1901 en ese corte. La [fila BM-03 de J1901](https://github.com/macrogrants/skydex/blob/69d881bb0a022962e6f8183f9a4fb5058e8e916c/findings/code/ztf-three-ellipsoidal-compact-binaries/benchmarks.csv#L4) recupera el período de 40,602 min. El alcance excluye OCR de imágenes, historial eliminado y PR cerrados fuera de la rama. La prioridad bibliográfica universal queda abierta sin una consulta exhaustiva de ADS.

**J0651 queda bien atribuido.** [Brown, Parmar y Kilic, §§3.3–3.5 y tabla 2](https://arxiv.org/pdf/2612.25616#page=7) dan $-9{,}20\pm0{,}15$ por O−C de ocho épocas MMT y $-9{,}20\pm0{,}06$ por ajuste bayesiano global de velocidades, excluida la época 4. R3 usa el segundo. Reobtengo $-9{,}040\pm0{,}146$ y, en BJD 2457753,375617, $765{,}20490241$ s frente a $765{,}2048862$ s, diferencia +16,21 μs (1,27 σ combinadas). Los residuos normalizados de los cuatro controles con sus referencias son J1539 +1,07, J0651 +1,01, J0533 +0,26 y [Gaia22ayj](https://arxiv.org/pdf/2501.01490#page=15) −0,60.

## 3. Procedencia, respuesta de Gaia y relojes

Reconté los 40 CSV y cotejé la [procedencia](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/data/archive_provenance.json) con el [suplemento R1](ASTRA_AUDIT_LISA_DWD_GW_DECAY_R1_SUPLEMENTO.zip). Desde el suplemento hasta la selección final, Z pasa de 15 516 a 14 389 y a 13 996 filas. PS1 pasa de 576 a 572 del objeto dominante, luego a 356 tras cortes y a 323 tras separar las 33 exploratorias de Gaia22ayj. Las 50 de J0651 entran. **13 996 + 699 + 323 = 15 018**. Ocho CSV PS1 reducidos carecen de `objID`. Verifiqué los diez identificadores mediante igualdad de las filas del objeto dominante en nueve campos comunes, con multiplicidades.

| Fuente | `objID` PS1 | Z | G | PS1 | σ 2028.0 / 2030.0 (s) | Máx. cambio de σ al dividir el paso, ajuste principal |
|---|---:|---:|---:|---:|---:|---:|
| J0722 | `85611105895350151` | 678 | 102 | 29 | 5,53 / 8,32 | 0,045 % |
| J2029 | `126693073428780744` | 1039 | 44 | 20 | 5,28 / 7,88 | 0,646 % |
| J1749 | `119292674803981331` | 2025 | 52 | 43 | 7,11 / 10,79 | 0,303 % |
| J1901 | `171792853559000466` | 4534 | 84 | 39 | 1,61 / 2,55 | 0,925 % |
| J0538 | `131860845113471532` | 673 | 66 | 18 | 4,46 / 7,48 | 0,069 % |
| J1539 | `168552348840033677` | 1570 | 58 | 35 | 3,24 / 4,68 | 0,484 % |
| J0651 | `142481028889298349` | 1262 | 60 | 50 | 8,61 / 12,58 | 0,147 % |
| J0533 | `110580833836074313` | 884 | 56 | 53 | 23,78 / 36,67 | 0,024 % |
| Gaia22ayj | `80951263605706214` | 359 | 95 | 0 | 10,63 / 17,31 | 0,015 % |
| J0643 | `111961009032069607` | 972 | 82 | 36 | 6,17 / 9,22 | 0,045 % |

Las dos últimas columnas describen `full` y la comprobación de §4. En J0533 y Gaia22ayj se propaga la fase del modelo Fourier con origen convencional. En J0643 la fila incluye PS1, mientras que el control nulo usa Z+G.

**AF→G.** Emparejé fuente y tránsito en el [producto CCD de ESA](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_photometry/ssec_dm_epoch_photometry_ccd.html). Coincide `g_n_obs` en 699/699. Hay 6070 CCD válidos, 512 tránsitos con los nueve y 452 sin marcas AF. De 84 G en J1901 quedan 53 sin marcas. Reconstruí `g_flux` con los pesos originales $1/\sigma_j^2$. El [modelo](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L547-L554) integra 4,4 s por CCD disponible, combina las bases ponderadas y forma un residuo G por tránsito. Los errores adicionales se aplican al nivel correspondiente.

El máximo relativo **9,901928435 × 10⁻⁸** cumple 9,902 × 10⁻⁸ en 699/699. La [cota abreviada del resumen](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/REPORT.md#L14) con signo ≤ y 9,90 × 10⁻⁸ solo la cumplen 698/699. La excepción es Gaia22ayj, tránsito `21945730834908958`. Decodifiqué `(int(transit_id) >> 17) * 204800e-9 / 21600`. En el intervalo cerrado OBMT [2227,8, 2242,7] caen **0/699**.

**Relojes.** Al omitir TCB→TDB con efeméride fija, las penalizaciones G de J0722, J0643, J0651, J0538 y J1539 suman 335,90 + 162,35 + 49,87 + 27,42 + 8,31 = **583,85**. Con reajuste completo quedan +93,48 en J0722 y +8,30 en J1539. Leer el punto medio TAI de PS1 como UTC cuesta +52,76 y +24,96, respectivamente. Añadir media exposición a ese punto cuesta +24,99 en J0722.

**ERFA, magnitud confirmada y trazabilidad parcial.** Recalculé con Astropy 8.0.3, pyERFA 2.0.1.5, efeméride interna e IERS local, `t.tdb + t.light_travel_time(sc, kind="barycentric")`. Usé inicio UTC más media exposición Z, punto medio TAI en PS1 y las mismas máscaras, G, geometría, pivote y rama. Obtengo 26,374 ms de RMS máximo en 1000 puntos MJD 55000–61000, 32,337 ms de RMS máximo real y 74,914 ms absolutos, ambos últimos en J0538.

En las diez selecciones finales, partiendo de `full` y reoptimizando ambos relojes con `_polish_3d_rescaled` a tolerancia $10^{-5}$, el máximo es **3,210 × 10⁻¹⁵ s/s** en J0643 (−2,665700 a −2,662490). Powell independiente da 3,2101 y con tolerancia $10^{-7}$ el primer método da 3,246, en las mismas unidades. El [registro](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/data/bjd_erfa_validation.json) da 1,06 % de σ como máximo relativo en J0538. Obtengo aproximadamente 1,07–1,09 % según el optimizador. El efecto es pequeño. La última cifra depende del reajuste. R3 [lee el JSON](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L2880) y carece del generador ERFA versionado pedido en R2. Conviene conservar ese contraste como cálculo auxiliar separado del entorno portátil.

## 4. Cronometraje y covarianzas

**Bloqueo 1 cerrado en los diez ajustes principales.** Repetí los perfiles con el estimador del [apéndice R2](ASTRA_AUDIT_LISA_DWD_GW_DECAY_R2.md#L385), ajusté los óptimos locales y resolví Δ = 1 por ambos lados. En los 20 extremos redondeados, la desviación máxima respecto de 1 es inferior a 0,0011. La [inversión directa](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L731-L790) usa diferencias centradas, incluidos los términos cruzados. Con $P_s=86400/f_0$, $P_d$ de catálogo en días, $u=t-t_{\rm ref}$ en días y $s=\max(1,\chi^2_{\min}/\nu)$, reproduje

$$
B=\operatorname{diag}(10^{-6},1/P_s,10^{-12}),\qquad
C=2s\,B H_x^{-1}B^\mathsf{T},\qquad
g=P_s(-u,1,u^2/(2P_d^2)),\qquad
\sigma_t^2=g C g^\mathsf{T}.
$$

$H_x$ es la Hessiana de χ² en las coordenadas reescaladas. La referencia lineal de O−C queda fija. Respeté la [convención de grados de libertad](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L626-L633) del paquete. En eclipses descuenta seis parámetros no lineales aunque el perfil condicionado varía tres. Conviene explicar este recuento al interpretar el χ² reducido. En Fourier se invierte el subespacio frecuencia y derivada. Recalculé con $h=(0{,}002\times10^6/T,\,0{,}0002P_s,\,\max(0{,}15\sigma_p,0{,}015))$ dividido por 10 y por 20. La tabla de §3 reproduce las siete parejas solicitadas y las tres restantes. El cambio máximo de las desviaciones marginales publicado es 0,925 % y, con los centros redondeados del JSON, vuelvo a obtener menos de 1 %. La rama rival de J2029 da 5,77 y 9,09 s.

**Fallo reproducible en un pronóstico secundario.** La [línea 914](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L905-L921) descarta el diagnóstico de cada rival. En J0538, `full.rival_modes[0]` es una rama del propio AF→G con Δ = 81,037, distinta de las soluciones de 4,4 s. Recuperé el mínimo desde el nodo 17 de 41, $p=-6{,}625$, con índice inicial 0 y los dos refinamientos de R3. Resultan $f_0=99{,}699553859488$, $\phi_0=0{,}800169149509$, $p=-6{,}717511075$ y χ² = 1472,207. Con $s=1324{,}56193/727$ y $\sigma_p\simeq0{,}206394$ se obtiene lo siguiente.

| Paso | σ de $p$ | σ 2028 (s) | σ 2030 (s) |
|---|---:|---:|---:|
| $h/10$, publicado en `rival_separation_forecasts` | 0,00960 | 0,862 | 1,078 |
| $h/20$ | 0,01748 | 1,345 | 1,779 |
| $h/40$ | 0,02949 | 2,000 | 2,800 |

La primera reducción cambia la σ de $p$ en **82,08 %** y las σ temporales en **56 % y 65 %**. El diseño PS1 tiene número de condición ≈448 frente a 9,21 en el óptimo preferido y una profundidad ajustada de −20,57 en flujo normalizado. Retiraría las barras de esa rama o las recalcularía mediante perfil estable. Su escaso apoyo deja intacto el resultado principal.

**Exposición, ciclos y forma.** La [tabla 3a](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/REPORT.md#L64-L76) conserva la plantilla de cada objeto en las cuatro variantes. En J0651 recupero −9,040 / −9,044 / −8,991 / −9,011 y en Gaia22ayj +2,722 / +2,142 / +2,718 / +2,912. El −8,530 de J0538 es el ajuste local antiguo. Repetí las 200 pruebas con $k=\pm1,\ldots,\pm10$ a derivada fija, limitadas a $(k\pm0{,}40)/T$. Ninguna vuelve a cero. La menor penalización escalada es 303,52 en J1749. Es una prueba de esas ramas a $p$ fijo.

Al liberar las cuatro anchuras junto a frecuencia, fase y derivada por SLSQP recupero J0722 −2,941, J2029 −2,928 / −3,928, J1749 −1,989, J1901 −1,213 y J0538 −8,551. En J1749 el centro sale del intervalo condicional [−2,706, −2,053]. En J0538 χ² baja a 1265,23. Varias anchuras llegan a límites. El [exportador](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L2990-L3003) retira los perfiles `prof_*`. Faltan los perfiles por modo y banda y la propagación de forma necesarios para interpretar las barras como errores totales.

**J2029, influencia de PS1.** Al omitir las 20 filas una por una recupero [−2,99546, −2,32498] en la rama preferida, compatible con [−3,00, −2,33] tras el redondeo intermedio de la tabla, y [−3,93898, −3,69658] en la rival. La fila 19, BJD 2456487,052596 y flujo 1,10443, desplaza $p$ en 0,573. Está fuera de eclipse.

**Prueba adicional del árbitro.** En la [base lineal](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L501-L518) de PS1 agrupado, la rama preferida de J2029 predice flujo instantáneo −0,374 en el centro primario, aunque el menor flujo modelado en las épocas muestreadas es +0,773. La rival ajusta una profundidad secundaria de −0,174. Impuse solo en PS1 $b_1,b_2\geq0$ y $b_0-b_1+b_3+b_4,\ b_0-b_2-b_3+b_4\geq0$, con índices desde cero. Proyecté el ajuste lineal en la métrica $X^\mathsf{T}WX$ y reoptimicé frecuencia, fase y derivada desde ambas ramas. Powell y Nelder–Mead confluyen cerca de −2,927 con el flujo primario en el límite. Esta sensibilidad a la extrapolación de la profundidad respalda E1. Una restricción exploratoria por sí sola no decide la órbita.

## 5. Calibración por bloques

**Bloqueo 2 cerrado para el estimador local.** Repetí los ensayos con el jacobiano analítico del apéndice R2, independiente del [solucionador de R3](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L1067-L1213), y las mismas series y semillas. En el orden de §3, con índice $i$ desde cero, usé $20261221+101i$, sumando 7 o 90 para las otras anchuras. J0643 usa $20261221+999$. Se invierte el signo de los residuos de la alternativa por serie y bloque. `least_squares` usa región de confianza y arranques en la solución, el nulo y, en J2029, la rival. Se incluye el óptimo restringido. La réplica cero recupera rama, χ² libre y nulo al milésimo. Frente al JSON, el máximo de la diferencia absoluta en $p$ es 0,0000363 y en Δ es 0,000413, **0,000 a tres decimales**.

Para cada inyección volví a minimizar a $p_{\rm real}$ fijo desde el óptimo recuperado. Conté $\Delta_j(p_{\rm real})=(\chi^2_{j,\rm fijo}-\chi^2_{j,\min})/\max(1,\chi^2_{j,\min}/\nu)\leq1$. Esto comprueba pertenencia al conjunto de perfil local de cada realización. Las barras son $q_{50}-q_{16}$ y $q_{84}-q_{50}$ antes del redondeo.

| Fuente | Δ réplica cero | Nulos ≥ dato | Percentil 95 / máx. Δ nulo | $q_{16}$ / $q_{50}$ / $q_{84}$ de $p$ | Barras − / + | Cobertura |
|---|---:|---:|---:|---:|---:|---:|
| J0722 | 136,215 | 0/300 | 3,659 / 7,104 | −3,0845 / −2,9270 / −2,7432 | 0,1575 / 0,1838 | 74/100 |
| J2029 | 29,168 | 0/300 | 2,793 / 6,567 | −3,0937 / −2,9290 / −2,8184 | 0,1647 / 0,1107 | 84/100 |
| J1749 | 20,555 | 0/300 | 6,668 / 11,288 | −2,8503 / −2,3135 / −1,8460 | 0,5368 / 0,4674 | 66/100 |
| J1901 | 85,461 | 0/300 | 4,238 / 7,525 | −1,4074 / −1,2395 / −1,0856 | 0,1680 / 0,1538 | 62/100 |
| J0538 | 330,697 | 0/300 | 3,269 / 9,038 | −8,6755 / −8,6111 / −8,4645 | 0,0644 / 0,1466 | 86/100 |

- **Cola individual.** $1/301=0{,}00332$ por rango y límite binomial unilateral al 95 % $1-0{,}05^{1/300}=0{,}00994$. Los cinco contrastes son condicionales. √Δ carece de calibración gaussiana global.
- **Cambio de modo.** Con frontera −3,45, pasan 6/100 de la principal de J2029 a la rival. Inyectando −3,8502 vuelven 24/100, con cobertura 62/100 y cuantiles −3,9902 / −3,7133 / −3,2763.
- **Anchura.** A 7/30/90 días, coberturas de 66/74/69 % en J0722, 75/66/72 % en J1749 y 87/86/84 % en J0538. Cada ensayo lateral da 0/100 excedencias. El control de anchura publicado abarca esas tres fuentes.
- **Convergencia.** Algunos arranques agotan 42 evaluaciones. Reintenté los fallidos a 30 días con 250 y añadí arranques al perfil restringido en ambas ramas de J2029, J1749 y J0538. Las coberturas se mantienen. En una inyección de J1749 mejoró el mínimo libre en Δ ≈ 0,084. Conviene registrar convergencia y verificar el orden entre mínimos.
- **Predicción.** Proyectando los parámetros recuperados menos los inyectados mediante $g$, la dispersión muestral en 2028/2030 es 9,18/14,96 s para J1749 y 2,14/3,25 s para J1901. Ambas exceden las σ formales. El ensayo conserva geometría Z, filas y entornos de búsqueda. Quedan fuera las pérdidas según profundidad, la correlación entre bandas con signos independientes, el barrido completo de ciclos y la selección posterior. La calibración local es válida para el alcance declarado en [R3 §4](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/REPORT.md#L121).

## 6. Mínimos externos, pronósticos y controles

### J0538 y CMO

**Bloqueo 3 cerrado en la inferencia y la [tabla 3b](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/REPORT.md#L78-L86), parcial en la figura 2.** La preferencia por AF→G se sustenta en §3 y en el χ² bruto de las mismas 757 observaciones, **1324,562 frente a 1339,231**, mejora de 14,669. Repetí la búsqueda antigua con mallas de 37 y 33 nodos. La secundaria queda a Δ = 2,436 del óptimo antiguo. Comparé los ocho mínimos y errores de [Antipin et al., tabla 3](https://arxiv.org/pdf/2511.01651#page=4), cinco de 2024 y tres de 2025, primero sin parámetros y luego restando un desfase ponderado común.

| Solución de archivo | $p$ | χ² fijo (8 gl) | Desfase (s) | χ² (7 gl) | χ² reducido | Residuo HiPERCAM (s) |
|---|---:|---:|---:|---:|---:|---:|
| AF→G, tres archivos | −8,6071 | 8,86 | −0,432 | **5,25** | 0,75 | −1,055 |
| AF→G, Z+G | −8,7913 | 13,76 | +0,268 | 12,38 | 1,77 | −1,438 |
| 4,4 s, global | −9,5477 | 219,24 | +2,764 | **71,57** | 10,22 | −2,193 |
| 4,4 s, secundaria | −8,5302 | 9,16 | −0,524 | **3,85** | 0,55 | −1,281 |

CMO **desfavorece la global antigua y discrimina poco cerca de −8,6**. Las cifras de la tabla usan únicamente errores de los mínimos. Como control adicional, incorporé la incertidumbre temporal correlacionada con $V=\operatorname{diag}(\sigma_i^2)+JCJ^\mathsf{T}$ y ajusté el desfase por mínimos cuadrados generalizados. Obtengo χ² ≈ 2,41, 25,93 y 2,36 para la primaria de tres archivos, global antigua y secundaria antigua. La lectura se mantiene. Los ocho tiempos solos dan $p=-9{,}146\pm3{,}165$ bajo ponderación por los errores tabulados, frente a $-11{,}6\pm2{,}2$ en la ecuación 2 del artículo.

La comparación es retrospectiva. La columna BJD de la fuente se ha interpretado como TDB. El cero absoluto subsegundo depende de confirmar la escala. [Wu et al.](https://arxiv.org/pdf/2612.28502#page=3) usan tres mínimos GTC adicionales sin tabularlos individualmente. R3 documenta su indisponibilidad en esa fuente y evita contarlos de nuevo con el $T_0$ publicado. El límite de 26 s se refiere al tiempo de viaje de la luz.

### Anclas de época y observabilidad

Reproduje los residuos frente a [Burdge et al., tablas 3 y 7](https://arxiv.org/pdf/2009.02567#page=11). J0722 da −710,136 s en fase cero y +1,138 s tras intercambiar eclipses. Los otros tres residuos son −0,405 s en J2029, +0,617 s en J1901 y −1,055 s en J0538. El máximo absoluto de 1,14 s está condicionado a esa asignación. Estas coincidencias de época prueban menos que una medida independiente de la derivada.

**J1749 queda correctamente fuera de las cuatro anclas.** Los −18,374 s de la época de 2019 requieren cautela. Para la [noche CHIMERA de 2020](https://arxiv.org/pdf/2009.02567#page=29) comprobé los ciclos 22378–22390 entre 04:42 y 09:59 UTC del 15 de julio. La propagación da −6,120 a −6,113 s con σ ≈ 9,997 s (−0,61 σ), suponiendo independientes época y período. Deben armonizarse los [campos antiguos 22367 y 9,84 s](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/data/external_timings.json#L30-L39) con ese diagnóstico. El ciclo 22367 era diurno.

**J2029.** Resolví $E=f_0u+\dot f u^2/2-\phi_0$ por rama para el mismo ciclo e invertí la corrección baricéntrica en Palomar. Las σ siguientes son locales en segundos y la diferencia es rival menos principal.

| 4 de agosto UTC | Ciclo | BJD TDB principal ± σ (s) | BJD TDB rival ± σ (s) | Diferencia (s) | Hora UTC aproximada, principal / rival |
|---|---:|---:|---:|---:|---|
| 2028 | 275950 | 2461987,81453249 ± 5,99 | 2461987,81437746 ± 6,66 | −13,40 | 07:24:43 / 07:24:30 |
| 2030 | 326325 | 2462717,81819000 ± 8,75 | 2462717,81790492 ± 10,23 | −24,63 | 07:30:01 / 07:29:36 |

En ambas ventanas la fuente alcanza ≈72,3° y el Sol está a ≈−39,1°. La conversión a UTC futura es orientativa. Las efemérides e intervalos están [congelados](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/REPORT.md#L187). Falta el criterio de discriminación de R2 §10.5. Al propagar $JCJ^\mathsf{T}$ entre las dos fechas obtengo correlaciones **0,9948 y 0,9924**. Tratar las fechas como independientes alteraría la prueba. Propongo, antes de observar, fijar identidad del eclipse, incertidumbre instrumental, covarianza conjunta y razón de verosimilitudes predictivas, con normalización por determinante. Un umbral posible es 10 a favor de una rama y resultado inconcluso por debajo, sujeto a validar el modelo de errores. Es una propuesta del árbitro.

### Controles

**Gaia22ayj.** G termina en 2019,923 y amplía el arco Z en 3,9365 años. Con 454 Z+G se obtiene $+2{,}722\pm0{,}253$ y χ² reducido 18,50. Antes del estallido, 347 filas dan $+1{,}949\pm0{,}545$. Después, 107 dan $+1{,}36\pm4{,}22$. El rival $p=0$ con salto de fase y escalón de frecuencia pierde Δ = 8,04 frente al modelo suave. La dispersión residual y la débil restricción posterior impiden afirmar continuidad estricta.

**J0643.** La caracterización He-sdO+WD concuerda con la descripción de [Stringer, Kupfer y Dorsch](https://arxiv.org/pdf/2303.05523#page=3). En Z+G recupero $+0{,}223\pm0{,}673$, √Δ = 0,334. Para inyecciones de −3 a +3 en pasos unitarios, 150 por nivel, con Δ > 9 y signo correcto (cualquier signo para cero), cuento **144, 88, 11, 0, 14, 90, 138**. El [código](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L1276-L1280) añade la verdad inyectada como arranque. Repetí sin esa ayuda y los siete recuentos se mantienen. En −3 y +3 dan **96,0 % y 92,0 %**, con intervalos Wilson al 95 % de 91,5–98,2 % y 86,5–95,4 %. El peor signo supera el 80 %. El intervalo central bajo el nulo es [−1,421, +1,360]. Al incluir PS1, el desfase simultáneo depende del modelo, −33,61 s lineal y +0,73 s cuadrático. Los −37,65 s descriptivos de PS1 no identifican un mecanismo.

## 7. Población, cinemática y LISA

Recalculé por mínimos cuadrados ponderados $\ln(-\dot P)-(5/3)\ln\mathcal M_{\rm modelo}$ sobre $\ln P$, con intercepto libre y varianza diagonal $(\sigma_p/p)^2+(5\sigma_{\mathcal M}/3\mathcal M)^2$.

| Muestra | Pendiente | Desviación de −5/3 (σ) | χ² / gl |
|---|---:|---:|---:|
| Ocho desprendidas | −1,69604 ± 0,08002 | −0,37 | 2,005 / 6 |
| Sin J1539 | −1,83782 ± 0,13760 | −1,24 | 0,401 / 5 |
| Sin J1539, J0651 ni J0533 | −1,83196 ± 0,20949 | −0,79 | 0,333 / 3 |

Con normalización GR fija obtengo χ² = 10,825 y 2,133 para ocho y cinco. Al retirar una de las cinco, la pendiente recorre [−1,904, −1,693]. Sustituir solo $p$ de J2029 por el rival da −1,844. El máximo cinemático con distancias adoptadas es 3,57 × 10⁻⁴ de la derivada observada y 3,83 × 10⁻⁴ de la prevista por GR. Importan la paralaje negativa de J1749 y la discrepancia 0,57 frente a 2,02 kpc de J2029.

**Consistencia cuadrupolar en una muestra seleccionada.** Las muestras se solapan. Las masas de modelo incorporan geometría y relaciones masa-radio, y algunas referencias incorporan información de la propia evolución orbital. La masa equivalente GR deriva de $\dot P$. En J0538 vale 0,3624 frente a 0,3294 ± 0,0238 masas solares de modelo. Estos datos dejan margen para mareas y terceros cuerpos. El bajo χ² de cinco desaconseja estrechar los errores por la dispersión residual.

Recalculé las ocho relaciones señal/ruido con $f=2/P$, cuatro años, densidad espectral unilateral de dos canales, respuesta 3/10 a baja frecuencia y $\rho=h_c/\sqrt{fS_n}$ según [Robson, Cornish y Liu](https://arxiv.org/pdf/1803.01944#page=4). Para J0538 resultan 110,83 y 94,52 con masa equivalente y de modelo. La [advertencia en la tabla 6b](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/REPORT.md#L144-L146) cumple R2. La combinación en cuadratura con el cambio unilateral $i\to i-1^\circ$ describe sensibilidad ilustrativa. Una incertidumbre física requeriría distribuciones conjuntas individuales.

## 8. Ejecución en frío, integridad y escala

Ejecuté en una copia recién creada bajo `%TEMP%`, con un hilo numérico, Python 3.12.0, NumPy 2.3.5, SciPy 1.18.0, Matplotlib 3.10.8 y Pillow 12.0.0. Separé la comprobación astrométrica, incluidos sus avisos sobre fechas futuras, de estas dos ejecuciones.

```text
python -B -W error::RuntimeWarning -W error::DeprecationWarning reproduce_all.py
python -B verify_bundle.py --verify-sums
VERIFY_BUNDLE_R3_OK | targets=10 | verdicts=9 | counterfactuals=13/13 | figures=4/4 | manifest_files=55
```

| Proceso | Segundos | Retorno | Avisos | stderr |
|---|---:|---:|---:|---:|
| Reproducción | 434,108 | 0 | 0 | 0 B |
| Verificación | 1,731 | 0 | 0 | 0 B |

Comprobé por separado **55/55 SHA-256** y **56/56 archivos idénticos** al incluir el manifiesto. En los tres originales comparé inventario, tamaño, SHA-256 y fecha de modificación antes y después. Sin cambios. R1 ya contenía además un archivo `.pyc` ajeno al manifiesto, preservado.

| Original | Entradas válidas | SHA-256 de `SHA256SUMS.txt` |
|---|---:|---|
| `bundle_p2` | 39/39 | `e1256f92cad5c3a23e644715d337fa0942de427225423ad02796aaa8ed5e427f` |
| `bundle_p2_v2` | 55/55 | `66c37c2afd67afdf20ccb4a88aa97252c26e13b842564f5c5dc3e0356417bfde` |
| `bundle_p2_v3` | 55/55 | `43658fc89f1b1f1c055511f28c4832db02063dec8507900e656d59d3271eafde` |

El caso base y **13/13 contrafactuales** (CF1–CF10 y CF11a/b/c) pasan. Los nueve grados coinciden con §1 y conservan la jerarquía, incluido el peor signo del control. El [verificador](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/verify_bundle.py#L135-L152) admite cambios de paso menores del 5 % en `full` y diferencias inferiores a 0,01 en $p$ y a 0,5 en Δ. Por eso apliqué los criterios más estrictos del encargo por separado. El replay regenera el JSON de resultados y los cuatro PNG. Los informes Markdown y el contraste ERFA permanecen estáticos.

## 9. Inspección gráfica y paridad editorial

Inspeccioné los cuatro PNG a escala nativa 1:1, en 24 regiones contiguas con solape de borde y sin remuestreo. Metadatos de 299,9994 ppp en ambos ejes, equivalentes a 300 ppp. Contrasté los rótulos, límites y puntos con el cálculo y las tablas. **No se cumple la ausencia de recortes y solapamientos** que declara el anexo.

| Figura y dimensiones | Concordancia | Defecto reproducible |
|---|---|---|
| [1 · Curvas plegadas](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/figures/fig1_multifacility_eclipses.png), 4380 × 2520 | Correctos el origen Fourier, la referencia `zg` de 30 s y la advertencia de medio período. | El [límite superior](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L2433-L2440) de 1,38 deja fuera 1 punto Z de J0722 y 15 de J2029, con máximos 1,469 y 1,495. Siguen en el ajuste. |
| [2 · O−C](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/figures/fig2_15yr_oc_parabolas.png), 4380 × 2550 | Bandas principales corregidas, rival de J2029 visible con Δ = 1,93 y global de 4,4 s sin traslación arbitraria. | El [recuadro](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L2529-L2540) dibuja solo AF→G preferida y 4,4 s global. La [nota](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L2571-L2575) da 5,25 / 71,6 / 3,85. Faltan la serie secundaria −8,530 y la solución Z+G con 12,38. Los ejes del panel cruzan etiquetas del recuadro. |
| [3 · Perfiles y calibración](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/figures/fig3_profile_clock_nulls.png), 4380 × 2520 | Cinco penalizaciones G, dos PS1, raíces, duraciones y barras centradas en la mediana correctas. | En el panel de inyecciones los centros de J0722 y J2029 quedan a unos 2 píxeles para símbolos de unos 23. Se distinguen cuatro de cinco. [Unir nodos de dos mallas](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L2607-L2624) tampoco entrega perfiles continuos por rama. |
| [4 · Población y controles](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/figures/fig4_gr_population_and_lisa.png), 4140 × 2820 | Valle de LISA despejado, fin de G en 2019,923 y −38 s asociados a la referencia lineal PS1. | En [4d](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/reproduce_all.py#L2844-L2859) el máximo 102 s recorta la curva de Gaia22ayj en 2014,50, 2014,75 y 2015,00 (120,40, 111,79 y 103,49 s). Son predicciones de la curva. Los puntos medidos caben. |

**Ejemplo decisivo en la figura 2.** En el segundo mínimo CMO, ciclo −25227, el error de 0,0000429 d equivale a 3,70656 s. Los extremos inferiores de las dos series dibujadas llegan a **−7,569 y −7,289 s**. El recuadro termina en **−5,5 s**. La mención de la secundaria en la leyenda de la figura 3 tampoco permite cotejar sus ocho residuos.

La [afirmación de generación automática completa](../wave8_moonshots_superlatives/43_omega_tess_s88_108_wd_debris_and_ultracompact/bundle_p2_v3/REPORT.md#L9) excede el contenido reproducible. Además del máximo AF→G y los campos de J1749, hay barras verticales sin escapar que pueden romper las tablas Markdown en las líneas 104, 147, 197 y 199. El marcador CMO de 4a y los valores de 4,4 s en la leyenda de la figura 3 están escritos como constantes. La tabla 4c anuncia 100 nulos por anchura aunque la columna central usa correctamente 300.

## 10. Cierre acumulativo

| Condición de R2 §10 | Decisión R3 | Acción verificable que queda |
|---|---|---|
| 1 · Archivo y reloj | Cifras reconciliadas, trazabilidad parcial | Versionar el cálculo ERFA con semillas de ajuste y tolerancias. Unificar el máximo AF→G y los campos de CHIMERA. |
| 2 · Cronometraje | Principales y CMO aceptados, covarianzas por modo incompletas | Guardar el diagnóstico de cada rama. Retirar o recalcular la incertidumbre inestable. Exportar perfiles, geometría, origen y covarianzas por modo y banda, incluidas las efemérides antiguas de J0538. |
| 3 · Calibración | Aceptada en el alcance local | Documentar convergencia y sensibilidad a profundidad. Para atribuir cobertura a toda la búsqueda, repetir selección, ajuste de forma, ciclos y decisión de promoción en cada réplica. |
| 4 · Física | Cerrada para consistencia y sensibilidad | Conservar el alcance de §7. Una afirmación causal o una incertidumbre física conjunta exigirían evidencia adicional. |
| 5 · Presentación y grado | Grados y reproducción confirmados, cierre editorial pendiente | Representar los cuatro modos de J0538, mostrar barras y puntos completos, separar los dos marcadores, generar las tablas desde la misma salida y fijar la decisión prospectiva de J2029. Repetir el cotejo y el replay en la siguiente versión. |

**Recomendación editorial.** Mantener los nueve grados y solicitar una revisión acotada. Los resultados principales sustentan un trabajo de cronometraje óptico multiarchivo con predicciones útiles. El fallo localizado de covarianza, la comparación gráfica incompleta y las condiciones documentales pendientes impiden certificar íntegramente esta versión. Los tres paquetes revisados se conservaron intactos.

**Limpieza bloqueada.** La revisión automática rechazó por política la eliminación de la carpeta de trabajo, también al limitarla al inventario verificado. Queda en `C:\Users\djime\AppData\Local\Temp\r3f43_5opiukfo` (255 archivos, **27 964 732 bytes**, 26,67 MiB).
