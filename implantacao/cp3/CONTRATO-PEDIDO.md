# Contrato JSON de pedidos CP3 — versão 1.0

Campanha O Trono das Cinco Chamas. MT02 autorizada em 27/12/2026 após aceite MT01. Contrato técnico subordinado ao E05 e Contratos V2; não altera governança. Pedido em historico/<sessão>/pedidos-cp3/<identificador>.json. O Mestre fornece análise; executor valida e prepara, nunca interpreta autonomamente nem aplica efeitos.

## Esquema normativo (JSON Schema 2020-12)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "properties": {
    "schema_version": {
      "const": "1.0"
    },
    "campaign_id": {
      "const": "1f5b0631-cee3-42a1-aa4a-b7fb67453163"
    },
    "session": {
      "type": "string",
      "pattern": "^SES-[0-9]{6}$"
    },
    "cause": {
      "type": "string",
      "minLength": 1
    },
    "author": {
      "const": "Mestre"
    },
    "authorization": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "reference": {
          "type": "string",
          "minLength": 1
        },
        "approved_by": {
          "type": "string",
          "minLength": 1
        }
      },
      "required": [
        "reference",
        "approved_by"
      ]
    },
    "expected_commit": {
      "type": "string",
      "pattern": "^[a-f0-9]{40}$"
    },
    "cp2": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "approved_commit": {
          "type": "string",
          "pattern": "^[a-f0-9]{40}$"
        },
        "approval_reference": {
          "type": "string",
          "minLength": 1
        },
        "source_path": {
          "type": "string",
          "minLength": 1
        },
        "source_sha256": {
          "type": "string",
          "pattern": "^[a-f0-9]{64}$"
        },
        "index_path": {
          "type": "string",
          "minLength": 1
        },
        "index_sha256": {
          "type": "string",
          "pattern": "^[a-f0-9]{64}$"
        }
      },
      "required": [
        "approved_commit",
        "approval_reference",
        "source_path",
        "source_sha256",
        "index_path",
        "index_sha256"
      ]
    },
    "lot": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "number": {
          "type": "integer",
          "minimum": 1
        },
        "kind": {
          "enum": [
            "analysis",
            "causal_reconciliation",
            "identity_audit",
            "consolidation"
          ]
        },
        "start": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 1
        },
        "end": {
          "type": [
            "integer",
            "null"
          ],
          "minimum": 1
        },
        "previous_approval": {
          "type": [
            "string",
            "null"
          ]
        }
      },
      "required": [
        "number",
        "kind",
        "start",
        "end",
        "previous_approval"
      ]
    },
    "coverage": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "position": {
            "type": "integer",
            "minimum": 1
          },
          "t": {
            "type": "string",
            "pattern": "^T-[0-9]{6}$"
          },
          "disposition": {
            "enum": [
              "occurrence",
              "no_occurrence",
              "candidate",
              "context_only"
            ]
          },
          "reason": {
            "type": "string",
            "minLength": 1
          }
        },
        "required": [
          "position",
          "t",
          "disposition",
          "reason"
        ]
      }
    },
    "occurrences": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "key": {
            "type": "string",
            "minLength": 1
          },
          "title": {
            "type": "string",
            "minLength": 1
          },
          "category": {
            "enum": [
              "fato",
              "percepcao",
              "relato",
              "intencao",
              "hipotese",
              "decisao",
              "compromisso",
              "efeito"
            ]
          },
          "epistemic_state": {
            "type": "string",
            "minLength": 1
          },
          "agent": {
            "type": "string",
            "minLength": 1
          },
          "time": {
            "type": [
              "string",
              "null"
            ]
          },
          "location": {
            "type": [
              "string",
              "null"
            ]
          },
          "description": {
            "type": "string",
            "minLength": 1
          },
          "cause": {
            "type": "string",
            "minLength": 1
          },
          "evidence": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^T-[0-9]{6}$"
            },
            "minItems": 1,
            "uniqueItems": true
          },
          "destination": {
            "type": "string",
            "minLength": 1
          },
          "effect_key": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "key",
          "title",
          "category",
          "epistemic_state",
          "agent",
          "time",
          "location",
          "description",
          "cause",
          "evidence",
          "destination",
          "effect_key"
        ]
      }
    },
    "candidates": {
      "type": "array",
      "items": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "key": {
            "type": "string",
            "minLength": 1
          },
          "status": {
            "enum": [
              "open",
              "resolved",
              "rejected"
            ]
          },
          "description": {
            "type": "string",
            "minLength": 1
          },
          "evidence": {
            "type": "array",
            "items": {
              "type": "string",
              "pattern": "^T-[0-9]{6}$"
            },
            "minItems": 1
          },
          "resolution": {
            "type": [
              "string",
              "null"
            ]
          }
        },
        "required": [
          "key",
          "status",
          "description",
          "evidence",
          "resolution"
        ]
      }
    }
  },
  "required": [
    "schema_version",
    "campaign_id",
    "session",
    "cause",
    "author",
    "authorization",
    "expected_commit",
    "cp2",
    "lot",
    "coverage",
    "occurrences",
    "candidates"
  ]
}
```

## Invariantes semânticas obrigatórias

- expected_commit identifica a base anterior à publicação do pedido; executor deve conferir ancestralidade e que somente a inclusão autorizada do pedido separa a base do checkout, ou rejeitar e reconciliar. CP2 aprovado deve ser ancestral e fontes devem coincidir em bytes e hashes. Caminhos devem pertencer à sessão e ao índice oficial, sem travessia de diretórios.
- Para analysis, start/end não nulos, intervalo inclusivo, cobertura exatamente uma entrada por posição e T oficial correspondente; context_only só fora do intervalo e não conta como cobertura. Outros tipos têm start/end nulos e cobertura referencial conforme escopo autorizado. Sessão 8: lotes 1–8 de 15 posições, 9 de 121–132, 10 causal, 11 auditoria, 12 consolidação. Não generalizar essa divisão para outras sessões.
- Lote 1 exige aceite CP2; seguintes exigem prova de aceite do lote anterior, não mera declaração. Autorização deve ser verificável e específica. Chaves estáveis e únicas por sessão; evidências T existentes da mesma sessão; ocorrências podem reunir vários T e vice-versa. Conferir candidatos anteriores e não descartá-los silenciosamente. Causa, agente, estado epistêmico e encaminhamento explícitos; tempo/local desconhecidos ficam null. Não converter intenção, relato ou descrição em efeito. effect_key identifica efeito histórico para deduplicação, não autoriza lançamento mecânico. Rejeitar duplicação contra histórico e pedido; conciliar retorno incerto antes de repetir. Emissão I exclusivamente pelo motor oficial; IDs não são fornecidos pelo pedido. Histórico é proprietário das ocorrências; destination indica encaminhamento, não autorização de escrita em outros proprietários.
- Pedido sem ocorrências é válido se cobertura e justificativas completas. Candidatos resolvidos/rejeitados exigem resolução e evidência. Consolidação exige cobertura integral e conciliação de todos os lotes; não concede aceite automático. Nenhum CP4, XP ou alteração de ficha.

## Exemplo ilustrativo (não executável)

```json
{
  "schema_version": "1.0",
  "campaign_id": "1f5b0631-cee3-42a1-aa4a-b7fb67453163",
  "session": "SES-999999",
  "cause": "exemplo-nao-autorizado",
  "author": "Mestre",
  "authorization": {
    "reference": "EXEMPLO",
    "approved_by": "EXEMPLO"
  },
  "expected_commit": "0000000000000000000000000000000000000000",
  "cp2": {
    "approved_commit": "0000000000000000000000000000000000000000",
    "approval_reference": "EXEMPLO",
    "source_path": "historico/SES-999999/transcricoes/cp1-01/original.md",
    "source_sha256": "0000000000000000000000000000000000000000000000000000000000000000",
    "index_path": "historico/SES-999999/transcricoes/cp1-01/indice-cp2.json",
    "index_sha256": "0000000000000000000000000000000000000000000000000000000000000000"
  },
  "lot": {
    "number": 1,
    "kind": "analysis",
    "start": 1,
    "end": 1,
    "previous_approval": null
  },
  "coverage": [
    {
      "position": 1,
      "t": "T-999999",
      "disposition": "no_occurrence",
      "reason": "Exemplo de mensagem operacional"
    }
  ],
  "occurrences": [],
  "candidates": []
}
```

Exemplo sintético, deliberadamente sem autorização ou fontes reais; não publicar como pedido. Validação executável e testes ficam para microtarefas posteriores. MT03 depende de aceite humano.
