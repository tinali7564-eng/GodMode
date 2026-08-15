{{/* Generate chart name */}}
{{- define "ideology-audit.name" -}}
{{- default .Chart.Name .Values.nameOverride -}}
{{- end -}}

{{- /* Generate full name */ -}}
{{- define "ideology-audit.fullname" -}}
{{- if .Values.fullnameOverride -}}
{{- .Values.fullnameOverride -}}
{{- else -}}
{{- printf "%s-%s" .Release.Name (include "ideology-audit.name" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}
{{- end -}}
