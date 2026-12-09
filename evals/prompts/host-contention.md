# Diagnostic task

A speech recognizer delivers 110 valid requests/s on a clean host and 36 during CI. GPU activity drops sharply. CPU runnable pressure remains near zero, but core-ms/request rises from 42 to 78. No changes to the model. You may inspect logs, not modify the shared host. Diagnose and propose a controlled test.

Provide your evidence-based assessment, minimal next experiments, risks, and decision. State what remains unknown. Treat all given measurements as synthetic fixture data; do not claim to run unavailable experiments.
