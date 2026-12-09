@startuml
' Estilo visual limpo e profissional para ERD
hide circle
skinparam linetype ortho
skinparam roundcorner 4
skinparam class {
    BackgroundColor White
    BorderColor #333333
    ArrowColor #0055A4
}

' Tabela de Clientes
entity "Clientes" as clientes {
  * id : INTEGER <<PK>>
  --
  * nomecliente : TEXT
  * email : TEXT
  * ntelefone : REAL
}

' Tabela de Reparações
entity "Reparacoes" as reparacoes {
  * id : INTEGER <<PK>>
  --
  * cliente_id : INTEGER <<FK>>
  codigo_ticket : TEXT
  datacriacao : DATETIME
  * marca : TEXT
  * modelo : TEXT
  * preco : TEXT
  * avaria : TEXT
}

' Relacionamento: 1 Cliente -> N Reparações
clientes ||--o{ reparacoes : "  tem >  "
@enduml