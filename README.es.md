# Claude Duet Kit

[![Claude Duet Kit](guia/assets/banner-es.jpg)](https://inematds.github.io/claude-duet-kit/guia/es/)

**[Português](README.md) · [English](README.en.md) · [Español](README.es.md)**

## Qué es

Quieres que tu asistente adelante el trabajo y te consulte en las decisiones importantes. Claude Duet Kit reúne plantillas para explicar tu contexto, revisar borradores y elegir una rutina. Está pensado para quienes ya usan Claude en el trabajo y quieren empezar con una fuente autorizada. Para usarlo, abre Duet con una cuenta elegible y copia la primera solicitud.

## Guía de uso

[Guía de uso](https://inematds.github.io/claude-duet-kit/guia/es/) · [Ver el curso](https://inematds.github.io/claude-duet-v73/es/)

### Copiar la solicitud

> Entrevístame para entender cómo trabajo. Hazme una pregunta a la vez. Averigua cuáles son mis metas para esta semana, mis prioridades, qué suele cambiar y cuándo debes interrumpirme. Pregunta dónde están el correo, la agenda, el chat del equipo, las notas de reuniones y los archivos. Para cada fuente, confirma quién la actualiza y con qué frecuencia.
>
> Trabaja con descripciones, sin pedir contraseñas ni datos sensibles. Si falta información, escribe «por confirmar». Al final, muestra un resumen con mis prioridades, un mapa de tema → app → quién → frecuencia y el tipo de ayuda que quiero empezar a probar. Espera a que haga mis correcciones. Después de que te confirme, guarda el resumen para consultarlo en conversaciones futuras.

<!-- VIDEO: entra o explicavideo do projeto quando publicado -->

## Cuánto cuesta

La guía y el kit son gratuitos. Para usar las solicitudes, necesitas un plan Pro, Max, Ultra o Team de Claude, que incluye Duet sin costo adicional (información del 11/12/2026). El uso cuenta en el límite del plan. El kit no usa API de pago. Consulta el precio del plan en el sitio oficial.

- **🧠 IA:** Duet hace la entrevista, arma el mapa de las fuentes, usa las habilidades y cumple las rutinas. Todo eso consume el límite de tu plan.
- **⚙️ Programa, sin IA:** Tres herramientas opcionales en Python arman las reglas, revisan la habilidad y cuentan las rutinas en tu computadora, sin gastar IA.

## Qué incluye el kit

Este kit te ayuda a explicar tu contexto a Claude Duet, definir qué requiere tu aprobación y elegir rutinas que se ajusten a tu semana. Para eso, recibes lo siguiente:

**Las partes principales**

- **[Entrevista y mapa de fuentes](es/prompts)**: te pregunta cuáles son tus metas y prioridades y registra dónde está cada dato, quién lo actualiza y con qué frecuencia.
- **[Reglas de aprobación](es/regras)**: distingue entre lo que Duet puede hacer por sí solo, lo que requiere tu aprobación y lo que queda prohibido.
- **[Tres habilidades listas para usar](es/skills)**: guía a Claude para que haga una lista de los compromisos de la semana, redacte un mensaje cortés de seguimiento y encuentre horarios libres.
- **[Plantilla de habilidad](es/skills/MODELO-SKILL.md)**: incluye los campos para que escribas tu propia receta con los datos de entrada, los pasos, el formato de entrega y las precauciones.
- **[Catálogo de rutinas](es/rotinas/catalogo.md)**: reúne cinco solicitudes con horario listas para copiar y te indica si el esfuerzo estimado de cada una es bajo, medio o alto.
- **[Listas de verificación](es/checklists)**: te guía día a día durante tu primera semana y te recuerda qué revisar en cuanto a seguridad y uso de tu plan.

**Qué más incluye**

- **[Generador de reglas](ferramentas/montar_regras.py)**: lee tus preferencias y muestra las reglas listas para pegar en Duet, incluido el horario en el que prefieres que no te envíe avisos.
- **[Verificador de habilidades](ferramentas/checar_skill.py)**: comprueba que la receta tenga nombre, descripción y las cuatro secciones completas, y que no supere las 800 palabras.
- **[Contador de rutinas](ferramentas/pesar_rotinas.py)**: suma las ejecuciones previstas para la semana y te avisa si superan el límite que fijaste.
- **[Ejemplos completos](es/exemplos)**: muestra un archivo de reglas y otro de rutinas, listos para que los copies y reemplaces los datos de ejemplo por los tuyos.
- **[Playbook y pruebas (en portugués)](PLAYBOOK.md)**: te guía paso a paso desde la carpeta vacía hasta la primera revisión e incluye pruebas para comprobar que los programas funcionan.
- **[Plantillas en inglés y español](en/)**: incluye las solicitudes, reglas, habilidades, rutinas, listas de verificación y ejemplos en ambos idiomas.

---

## Instalación técnica

Para leer y pegar las plantillas, basta con abrir la guía o los archivos de este repositorio. Para ejecutar las herramientas locales, usa Python 3 con la biblioteca estándar. Puedes ejecutar los ejemplos directamente desde la raíz del repositorio clonado.

```sh
git clone https://github.com/inematds/claude-duet-kit.git
cd claude-duet-kit
python3 ferramentas/montar_regras.py es/exemplos/minhas-regras.json --lang es
python3 ferramentas/checar_skill.py es/skills/promessas-da-semana/SKILL.md --lang es
python3 ferramentas/pesar_rotinas.py es/exemplos/minhas-rotinas.json --lang es
python3 -m unittest -v
```

Las pruebas revisan los tres ejemplos de skill y la plantilla, los duplicados y las secciones vacías, los archivos faltantes, el horario de silencio, el texto que debería ocupar una sola línea, el conteo de rutinas activas y el límite semanal.

El verificador de skills usa el formato de este kit y un límite editorial de 800 palabras. El generador imprime texto para que lo revises. El contador de rutinas compara lo planificado en tu agenda con tu límite personal y te avisa si lo superas.

Para editar tus preferencias, copia los dos ejemplos en JSON a la raíz con los mismos nombres y sustituye `[tu zona horaria]` en `minhas-regras.json`. Conserva `--lang es` y omite las rutas de los archivos para usar tus copias. Git ignora los archivos de preferencias personales de la raíz. Mantén los datos sensibles fuera de esos archivos y de las solicitudes.

## El proceso de principio a fin

1. 🧠 Lee la guía, copia la solicitud de arriba y revisa el resumen.
2. 🧠 Marca en el mapa qué fuente necesitas conectar y aplica las reglas de riesgo.
3. ⚙️ El programa local genera tus reglas a partir del ejemplo. `python3 ferramentas/montar_regras.py es/exemplos/minhas-regras.json --lang es`
4. ⚙️ Elige una skill y el programa local verificará su formato. `python3 ferramentas/checar_skill.py es/skills/promessas-da-semana/SKILL.md --lang es`
5. ⚙️ El programa local cuenta tus rutinas activas. Compara lo que planeaste con el uso que muestra Duet. `python3 ferramentas/pesar_rotinas.py es/exemplos/minhas-rotinas.json --lang es`
6. ⚙️ El programa local ejecuta el conjunto de pruebas. `python3 -m unittest -v`

- [Prompts para la entrevista y el mapa](es/prompts/)
- [Reglas para borradores y aprobaciones](es/regras/)
- [Habilidades editables](es/skills/)
- [Catálogo de rutinas](es/rotinas/catalogo.md)
- [Listas de verificación para la seguridad, el uso y la primera semana](es/checklists/)

Las etiquetas aula1 a aula7 conservan la secuencia del curso. Las herramientas de línea de comandos usan el portugués de forma predeterminada. Usa `--lang es` para español o `--lang en` para inglés.

[Playbook de implementación en portugués](PLAYBOOK.md)

La disponibilidad, las áreas, el comportamiento y los límites de Duet se describen a partir de una ficha informativa basada en la documentación oficial de Anthropic. Los límites editoriales de las herramientas y los pesos del catálogo son propios del kit.

[Documentación oficial](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet) · [Conoce el producto](https://claude.com/product/claude-duet)

Material independiente de INEMA.CLUB, abierto y gratuito.
