# Revisión editorial: contrato de publicación

En el canal privado, el responsable registra la decisión y la aprobación del resumen exacto. El archivo que llega a Git contiene solamente los campos previstos en reports.schema.json. El archivo privado, recibo, identidad, pruebas y notas nunca entran a GitHub.

| Estado privado | Acción permitida |
| --- | --- |
| Recibido / clasificación | Evaluación, rechazo o aclaración privada |
| En revisión | Corroboración de identidad, fuentes y límites; no publicar |
| Preparado | Redacción neutral y minimización; segunda revisión según riesgo |
| Aprobado | Exportar manualmente exactamente el resumen aprobado |
| Publicado | Seguimiento, réplica, corrección o retiro |

`python3 scripts/validate_public_candidate.py archivo-publico.json` valida estructura de un único registro público sin escribir nada. No admite dossier/cola privada y no prueba aprobación humana, veracidad ni anonimización del texto. No enviar material no sanitizado a CI. El PR final de datos exige aprobación de la persona responsable, fuentes públicas revisadas, CI y comprobación de publicación. Si hay dudas, parar.
