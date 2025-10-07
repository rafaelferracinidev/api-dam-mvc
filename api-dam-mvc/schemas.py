from marshmallow import Schema, fields

# --- Schemas para Professor ---
class ProfessorSchema(Schema):
    id = fields.Int(dump_only=True)
    nome = fields.Str(required=True)
    idade = fields.Int()
    materia = fields.Str()
    observacoes = fields.Str()

    class Meta:
        description = {
            "nome": "Nome completo do professor.",
            "materia": "Matéria principal que o professor leciona.",
            "observacoes": "Informações adicionais sobre o professor."
        }

class ProfessorUpdateSchema(Schema):
    nome = fields.Str()
    idade = fields.Int()
    materia = fields.Str()
    observacoes = fields.Str()
    
    class Meta:
        description = {
            "nome": "Nome completo do professor.",
            "materia": "Matéria principal que o professor leciona.",
            "observacoes": "Informações adicionais sobre o professor."
        }

# --- Schemas para Turma ---
class TurmaSchema(Schema):
    id = fields.Int(dump_only=True)
    descricao = fields.Str(required=True)
    professor_id = fields.Int(required=True)
    ativo = fields.Bool()

    class Meta:
        description = {
            "professor_id": "ID do professor responsável (Foreign Key para Professor).",
            "descricao": "Nome ou descrição da turma."
        }

# --- Schemas para Aluno ---
class AlunoSchema(Schema):
    id = fields.Int(dump_only=True)
    nome = fields.Str(required=True)
    idade = fields.Int()
    turma_id = fields.Int(required=True)
    data_nascimento = fields.Date(format="%Y-%m-%d")
    nota_primeiro_semestre = fields.Float()
    nota_segundo_semestre = fields.Float()
    media_final = fields.Float()

    class Meta:
        description = {
            "turma_id": "ID da turma à qual o aluno pertence (Foreign Key para Turma)."
        }