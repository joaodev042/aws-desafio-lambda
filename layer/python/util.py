def valida_tarefa(dados):
    if 'description' not in dados or not dados['description'].strip():
        raise ValueError("Descrição da tarefa é obrigatória e não pode estar vazia.")
    return True


