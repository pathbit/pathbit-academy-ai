[English](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/POST_LINKEDIN.en.md) · [Español](https://github.com/pathbit/pathbit-academy-ai/blob/master/0003_rag_vector_database/article/POST_LINKEDIN.es.md)

Seu assistente citou a política antiga de reembolso? Antes de mexer no prompt, examine o trecho que chegou ao modelo.

No módulo 0003 da Pathbit Academy, desmontamos um fluxo de RAG desde a segmentação dos documentos até a geração. O laboratório em Python monta uma coleção Chroma e usa embeddings do Sentence-BERT. Para testar a geração, siga a configuração de Ollama ou Groq no guia.

O artigo propõe três verificações ao ajustar a arquitetura.

- Compare dois tamanhos de fragmento mantendo o corpus e as consultas.
- Entenda quais funções HNSW, busca híbrida e re-ranking cumprem no fluxo.
- Meça qualidade, memória e latência no seu corpus.

Separe os testes de recuperação dos testes da resposta. Métricas como faithfulness e relevância estimam aspectos diferentes da qualidade. Confira as citações contra o contexto enviado e revise exemplos em que a evidência esperada não aparece.

![Fluxo de recuperação e geração em RAG](https://raw.githubusercontent.com/pathbit/pathbit-academy-ai/master/0003_rag_vector_database/assets/02.png)

#InteligenciaArtificial #RAG #VectorDatabase #ChromaDB #Embeddings #Python #EngenhariaDeSoftware #PathbitAcademy
