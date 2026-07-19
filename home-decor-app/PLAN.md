# ReDecora — Plan MVP y Roadmap de producto

> **Concepto**: app que ayuda a la gente a mejorar la decoración de su casa. El usuario
> sube un vídeo o varias fotos de una estancia; la app la reconstruye virtualmente y
> genera sugerencias de mejora **basadas en los muebles que ya tiene** y en sus gustos
> personales.
>
> **Posicionamiento**: *"El diseñador de interiores que trabaja con tus muebles, no
> contra ellos."*

*Documento de trabajo — v1, julio 2026. Nombre "ReDecora" provisional.*

---

## 1. Resumen ejecutivo

El mercado de diseño de interiores con IA está saturado en el segmento "sube una foto
y te devuelvo un render bonito" (Interior AI, RoomGPT, Decoratly, Remodel AI…), pero
esos renders son inspiracionales, no accionables: sustituyen los muebles reales por
muebles inventados que no se pueden comprar ni colocar. En el otro extremo, los
planificadores 3D (Planner 5D, RoomSketcher) exigen que el usuario modele su casa a
mano, y los servicios con diseñador humano (Havenly, ~200 $/estancia) no escalan
(Modsy, el más parecido a este concepto, cerró en 2022 por ello).

**El hueco**: nadie responde bien a la pregunta que la mayoría de la gente se hace
realmente — *"¿qué hago con los muebles que ya tengo?"*. ReDecora ataca ese hueco en
tres niveles de valor creciente:

1. **Reorganización** de los muebles existentes (coste cero para el usuario, gancho de
   adquisición).
2. **Compra incremental**: "lo que más impacto tendría en tu salón es cambiar la
   alfombra y añadir una lámpara de pie" — con productos reales comprables
   (afiliación = monetización).
3. **Perfil de gustos** que aprende del feedback del usuario (retención).

La estrategia es llegar al producto final completo (vídeo → reconstrucción 3D →
diseñador IA personal) en 4 fases a lo largo de ~24 meses, validando en cada fase
antes de invertir en la siguiente. El MVP (Fase 1, ~4 meses) evita deliberadamente la
reconstrucción 3D completa — la parte más cara y arriesgada — y valida la propuesta de
valor con fotos + visión por computador + IA generativa.

---

## 2. Visión de producto final

Al final del roadmap, la experiencia completa es:

1. **Captura**: el usuario graba un vídeo lento recorriendo la estancia (o sube 6–10
   fotos). Sin LiDAR obligatorio, sin hardware especial.
2. **Reconstrucción**: la nube genera un gemelo digital 3D navegable de la estancia
   (Gaussian Splatting / fotogrametría) con dimensiones reales.
3. **Inventario**: la app detecta y cataloga cada mueble y objeto decorativo: tipo,
   dimensiones, estilo, color, estado.
4. **Perfil**: quiz de estilo inicial + restricciones prácticas (presupuesto, niños,
   mascotas, alquiler sin obras) + aprendizaje continuo del feedback (like/dislike
   sobre propuestas).
5. **Sugerencias en tres niveles**:
   - *Reorganiza* (gratis): nuevas distribuciones del mobiliario existente
     optimizando circulación, luz natural y puntos focales, renderizadas sobre el
     espacio real del usuario.
   - *Mejora* (freemium): cambios de bajo coste — pintura, textiles, iluminación,
     láminas — con productos reales enlazados.
   - *Transforma* (premium): rediseño ambicioso por fases, con lista de compra
     priorizada por impacto/€ y visualización 3D del resultado.
6. **Compra**: cada producto sugerido es real, está en stock y se compra con un tap
   (afiliación multi-retailer; a largo plazo, marketplace propio).
7. **Iteración**: el usuario mueve muebles en el gemelo 3D, pide variantes a un chat
   de diseño, y guarda/comparte sus proyectos.

---

## 3. Diferenciación frente a la competencia

| Competidor | Qué hace | Qué NO hace (nuestro hueco) |
|---|---|---|
| Interior AI, RoomGPT, Decoratly, Remodel AI | Render generativo desde 1 foto, 30+ estilos | Ignora los muebles reales; nada es comprable; sin geometría del espacio |
| IKEA Kreativ | Escaneo 3D de la estancia, borrar muebles, colocar catálogo IKEA | Solo vende IKEA; no optimiza lo que ya tienes; sin perfil de gustos |
| Planner 5D, RoomSketcher, HomeByMe | Planificador 3D preciso con catálogo | El usuario modela todo a mano; sin IA de sugerencias sobre lo existente |
| Havenly (~199 $/estancia) | Diseñador humano + IA, quiz de estilo | Caro, lento (1–2 semanas), no escala; no reconstruye tu espacio |
| Polycam, Luma AI | Escaneo 3D de calidad desde móvil | Solo captura; cero capa de diseño/sugerencias/compra |

**Ventajas defendibles a construir**: (a) el dataset propietario de
⟨espacio real + inventario + gustos + qué sugerencias aceptó el usuario⟩, que mejora el
motor de recomendación con cada uso; (b) la integración extremo a extremo
captura → diseño → compra, que ningún competidor cubre completa.

---

## 4. Roadmap por fases

```
2026                    2027                              2028
Q3        Q4            Q1        Q2        Q3        Q4  Q1─►
├─Fase 0──┼───Fase 1────┼─────Fase 2────────┼────Fase 3───┼──Fase 4──►
 Validación  MVP fotos     Vídeo → 3D          Marketplace +   Escala &
 (6 sem)     (4 meses)     (6 meses)           personalización B2B
                                               profunda (6 m)
```

| Fase | Duración | Objetivo | Criterio para pasar a la siguiente |
|---|---|---|---|
| **0 — Validación** | 6 semanas | Confirmar demanda y disposición a pagar antes de escribir código de producto | ≥40 % de entrevistados con el problema; lista de espera ≥500; prototipo Wizard-of-Oz con ≥30 % de sugerencias aceptadas |
| **1 — MVP (fotos)** | 4 meses | Producto usable: fotos → inventario → sugerencias accionables | ≥30 % retención semana 4; ≥25 % de usuarios aceptan ≥1 sugerencia; primeros ingresos por afiliación |
| **2 — Vídeo → 3D** | 6 meses | El gemelo digital: vídeo → reconstrucción → reorganización visual sobre el espacio real | ≥70 % de escaneos completados con éxito; NPS del render ≥40; coste de reconstrucción <0,50 €/estancia |
| **3 — Marketplace + personalización** | 6 meses | Monetización seria: multi-retailer, listas de compra por fases, perfil de gustos con aprendizaje | Ingreso medio/usuario activo cubre CAC; conversión afiliación ≥3 % |
| **4 — Escala & B2B** | continuo | Nuevos mercados y segmentos: inmobiliarias (home staging virtual), retailers (SDK "ver en tu casa"), reformas | — |

---

## 5. Fase 0 — Validación (6 semanas, pre-producto)

Sin código de producto. Objetivo: matar o confirmar hipótesis con el mínimo gasto.

- **Semanas 1–2 — Descubrimiento**: 25–30 entrevistas con el segmento objetivo
  (personas de 25–45 años que se acaban de mudar, alquilan, o declaran "mi casa no me
  gusta pero no sé por qué"). Hipótesis a validar: H1 el dolor existe y es frecuente;
  H2 prefieren optimizar lo existente antes que comprar; H3 grabarían un vídeo de su
  casa a cambio de sugerencias.
- **Semanas 2–4 — Smoke test**: landing con la propuesta de valor + lista de espera.
  2–3 k € en ads (Instagram/TikTok/Pinterest, donde vive el contenido de decoración)
  para medir CTR y coste por registro.
- **Semanas 3–6 — Wizard of Oz**: 15–20 usuarios de la lista envían fotos de su
  salón por un formulario; un diseñador (humano) + herramientas IA actuales generan
  las sugerencias a mano imitando el output futuro del producto. Se mide: ¿entienden
  las sugerencias?, ¿las ejecutan?, ¿pagarían? A la vez, *spike* técnico: probar el
  pipeline de visión (detección de muebles + profundidad) sobre esas mismas fotos
  reales para dimensionar la Fase 1.

**Entregables**: informe de validación, ICP definido, backlog priorizado del MVP,
decisión go/no-go.

---

## 6. Fase 1 — MVP "fotos" (4 meses)

### 6.1 Alcance funcional (MoSCoW)

**Must have**

| # | Funcionalidad | Descripción |
|---|---|---|
| M1 | Onboarding + quiz de estilo | 8–10 pantallas visuales (elige entre pares de imágenes); produce un vector de estilo inicial. Registro con e-mail/Apple/Google |
| M2 | Captura guiada por fotos | Flujo que pide 4–8 fotos de la estancia con guía en pantalla (esquinas, altura, luz). Validación de calidad en el dispositivo |
| M3 | Inventario automático de muebles | Detección y clasificación de muebles/objetos (tipo, color, material estimado, estilo). El usuario corrige/confirma con 2 taps por objeto |
| M4 | Sugerencias "Reorganiza" | 2–3 propuestas de redistribución del mobiliario existente, explicadas en lenguaje natural con diagrama 2D cenital (no 3D todavía) y el porqué (circulación, luz, focal) |
| M5 | Sugerencias "Mejora" | 3–5 cambios de bajo coste con producto real enlazado (afiliación Amazon + 1–2 retailers de decoración). Render generativo *img2img* que conserva la geometría y los muebles reales de la foto |
| M6 | Feedback loop | Like/dislike/“ya lo hice” por sugerencia; alimenta el perfil de gustos |
| M7 | Proyecto guardado | Una estancia por usuario gratis; historial de propuestas |

**Should have**: chat de diseño ("¿y si el sofá fuera verde?") sobre la estancia ya
procesada; compartir propuesta como imagen.

**Could have**: segunda estancia (de pago); modo "antes/después" para redes sociales.

**Won't have (todavía)**: vídeo, reconstrucción 3D, vista navegable, marketplace
propio, Android si el equipo es pequeño (iOS primero — el segmento early-adopter de
decoración sobreindexa en iOS; web como fallback).

### 6.2 User journey del MVP

```
Descarga → Quiz estilo (2 min) → Captura guiada (3 min) → Procesado (~60 s)
   → "Tu salón: 12 objetos detectados" (confirma inventario)
   → 2 propuestas Reorganiza (gratis) + 3 Mejora con productos
   → feedback → paywall suave: más propuestas / más estancias / chat
```

### 6.3 Arquitectura técnica

```
┌─ App iOS (Swift/SwiftUI) ── captura guiada, validación de fotos on-device
│
├─ API backend (FastAPI/Python) ─ auth, proyectos, colas de trabajo
│
├─ Pipeline IA (workers GPU, colas asíncronas)
│   1. Preproceso: calidad, deduplicación, orientación
│   2. Percepción: detección/segmentación de muebles (modelo VLM/detector
│      open-source ajustado) + estimación de profundidad monocular
│      + estimación de layout de la estancia (paredes, ventanas, puertas)
│   3. Razonamiento: LLM multimodal (Claude) con contexto = inventario
│      estructurado + layout + perfil de gustos + reglas de diseño de
│      interiores codificadas → sugerencias estructuradas (JSON)
│   4. Visualización: diagrama 2D generado programáticamente (Reorganiza)
│      + img2img con control de estructura (Mejora) para renders que
│      respetan la foto original
│
├─ Catálogo de productos: feeds de afiliación normalizados (Amazon PA-API
│   + 1–2 retailers), con embeddings de estilo para el matching
│
└─ Datos: Postgres (usuarios/proyectos) + almacenamiento de objetos (fotos)
    + tabla de eventos (feedback) — el germen del dataset propietario
```

Decisiones deliberadas del MVP:

- **Nada de 3D real**: profundidad monocular + layout 2D bastan para razonar sobre
  distribución. La reconstrucción llega en Fase 2 sobre un producto ya validado.
- **LLM multimodal como motor de razonamiento** en lugar de un sistema de reglas
  puro: velocidad de iteración de prompts frente a meses de ingeniería; las reglas de
  diseño (pasillos ≥70 cm, TV a distancia 1,5–2,5× la diagonal, etc.) van en el
  contexto como conocimiento verificable.
- **Humano en el loop interno las primeras semanas**: revisión editorial de las
  sugerencias antes de enviarlas (cola de moderación) hasta que la tasa de calidad
  supere el umbral; es además etiquetado gratis para mejorar el sistema.

### 6.4 Equipo y coste estimado (Fase 1)

| Rol | Dedicación |
|---|---|
| Product/founder | 100 % |
| Ingeniero iOS | 100 % |
| Ingeniero backend + ML (o 1+1 si hay presupuesto) | 100 % |
| Diseñador producto (UI + dirección de arte de renders) | 50 % |
| Interiorista asesor (reglas de diseño, control de calidad) | 20 % |

Coste aproximado 4 meses, equipo mínimo en España: **90–140 k €** (salarios) +
5–10 k € (GPU/inferencia/APIs) + 5 k € (ads de la beta). Con 2 fundadores técnicos,
sensiblemente menos.

### 6.5 Plan de ejecución (16 semanas)

| Semanas | Hito |
|---|---|
| 1–2 | Setup, diseño UX de captura y quiz, esquema de datos, elección de modelos de percepción |
| 3–6 | Pipeline de percepción end-to-end sobre fotos reales de la Fase 0; app: onboarding + captura |
| 7–10 | Motor de sugerencias (prompting + reglas + evaluación con el interiorista); app: inventario + pantallas de propuestas |
| 11–12 | Integración de catálogo de afiliación + matching de productos; renders img2img |
| 13–14 | Beta cerrada (los 500 de la lista de espera), cola de moderación humana, telemetría completa |
| 15–16 | Iteración sobre datos de beta, paywall, lanzamiento soft en App Store (España) |

### 6.6 Métricas de éxito del MVP

- **Activación**: ≥60 % de quienes empiezan la captura completan el flujo hasta ver
  propuestas.
- **Calidad percibida**: ≥25 % de usuarios marcan ≥1 sugerencia como "la voy a hacer /
  hecha"; valoración media de propuestas ≥4/5.
- **Retención**: ≥30 % vuelven en la semana 4 (segunda estancia, variantes, chat).
- **Monetización temprana**: CTR a producto ≥8 %; primeras conversiones de afiliación;
  ≥3 % de beta testers pagan el tier premium.
- **Datos**: ≥80 % de inventarios confirmados sin correcciones mayores (proxy de
  calidad de percepción).

---

## 7. Fase 2 — Vídeo → reconstrucción 3D (6 meses)

El salto de producto: del collage de fotos al **gemelo digital**.

- **Captura por vídeo**: recorrido guiado de 60–90 s (overlay de trayectoria en AR,
  detección de velocidad/blur en tiempo real). LiDAR usado si existe, nunca requerido.
- **Reconstrucción en la nube**: pipeline Gaussian Splatting / fotogrametría
  (evaluar construir sobre open source — Nerfstudio/gsplat — vs. API de terceros al
  principio para acortar time-to-market, con plan de internalización por coste).
  Objetivo: <10 min de procesado, <0,50 €/estancia a escala.
- **Escala métrica**: dimensiones reales vía ARKit/ARCore durante la captura (la
  reconstrucción sola no da escala absoluta fiable).
- **Segmentación 3D del inventario**: cada mueble como objeto separable y movible
  dentro del gemelo.
- **"Reorganiza" en 3D**: las propuestas de distribución se muestran ahora *sobre el
  espacio real navegable*, con modo antes/después. Esta es la experiencia "wow" que
  ningún competidor tiene.
- **Editor ligero**: arrastrar muebles en el gemelo con validación de colisiones y
  paso libre.

Riesgo principal de la fase: variabilidad de calidad de capturas de usuarios reales.
Mitigación: la captura guiada es un producto en sí misma (invertir en UX + rechazo
temprano con re-toma), y *fallback* automático al flujo de fotos de Fase 1 cuando la
reconstrucción falla.

---

## 8. Fase 3 — Marketplace y personalización profunda (6 meses)

- **Multi-retailer**: 5–10 feeds (IKEA, Maisons du Monde, Westwing, Zara Home,
  Amazon…), normalización de catálogo con embeddings de estilo + dimensiones; filtro
  duro por "cabe en tu espacio" usando el gemelo 3D.
- **Listas de compra por fases**: la propuesta "Transforma" se descompone en etapas
  priorizadas por impacto/€ dentro del presupuesto declarado.
- **Perfil de gustos v2**: modelo de preferencias entrenado con el feedback
  acumulado (el dataset propietario empieza a ser foso competitivo).
- **Monetización madura**: suscripción premium (estancias ilimitadas, chat avanzado,
  renders alta resolución) + afiliación + *leads* cualificados a interioristas
  humanos para quien quiera ejecución profesional (el modelo Havenly, pero como
  upsell, no como núcleo).
- **Android + web completa**; expansión a 2–3 mercados europeos.

---

## 9. Fase 4 — Escala y B2B (continuo)

- **Inmobiliario**: home staging virtual desde el vídeo del piso (agencias pagan por
  volumen; sinergia directa con el pipeline de Fase 2).
- **Retail**: SDK/API "ver en tu casa" para e-commerce de muebles — el gemelo del
  usuario como canal de distribución.
- **Reformas ligeras**: presupuestos de pintura/suelos/iluminación sobre las
  dimensiones reales del gemelo, con partners locales.

---

## 10. Modelo de negocio (resumen)

| Fuente | Fase | Mecánica |
|---|---|---|
| Afiliación | 1+ | 3–8 % de comisión sobre productos comprados desde sugerencias |
| Suscripción premium | 1 (soft) → 3 (núcleo) | 6–10 €/mes: estancias ilimitadas, chat, renders HD, listas por fases |
| Leads a profesionales | 3+ | Interioristas/reformistas pagan por proyecto cualificado (con gemelo 3D incluido — un lead mucho más valioso que un formulario) |
| B2B (staging, SDK) | 4 | Por volumen / licencia |

**Unit economics objetivo (Fase 3)**: CAC < 8 € (contenido antes/después es
orgánicamente viral en Instagram/TikTok/Pinterest), ARPU anual > 25 € combinando
afiliación + premium.

---

## 11. Riesgos principales y mitigaciones

| Riesgo | Prob. | Impacto | Mitigación |
|---|---|---|---|
| La percepción (inventario) falla en casas reales desordenadas | Alta | Alto | Confirmación por el usuario con UX de 2 taps; humano en el loop en beta; el spike de Fase 0 dimensiona el problema antes de comprometerse |
| Las sugerencias parecen genéricas ("pon plantas") | Media | Alto | Interiorista en el equipo definiendo reglas y evaluando; sugerencias siempre ancladas a objetos concretos del inventario del usuario; evaluación ciega semanal |
| Reconstrucción 3D cara o frágil (Fase 2) | Media | Alto | No entra hasta validar demanda; empezar con API de terceros; fallback a flujo de fotos |
| Big tech (IKEA, Google) absorbe la funcionalidad | Media | Medio | IKEA solo venderá IKEA; nuestro foso es la neutralidad multi-retailer + el dataset de gustos; velocidad |
| Afiliación insuficiente para sostener el negocio | Media | Medio | Diversificación desde el diseño: premium + leads; la afiliación sola nunca es el plan |
| Privacidad (vídeos del interior de casas) | Baja | Alto | Minimización de datos, borrado de originales tras procesar (opt-in para investigación), cifrado, RGPD desde el día 1 — es también argumento de marketing |

---

## 12. Próximos pasos inmediatos

1. Validar este plan y fijar el nombre/marca definitivos.
2. Redactar el guion de entrevistas y lanzar la landing de lista de espera (Fase 0,
   semana 1).
3. Diseñar en Figma las 5 pantallas clave del MVP (quiz, captura, inventario,
   propuesta Reorganiza, propuesta Mejora) para usarlas en entrevistas y smoke test.
4. Spike técnico con 10 fotos reales: detector de muebles + profundidad + prompt de
   sugerencias, para calibrar la calidad alcanzable hoy.
