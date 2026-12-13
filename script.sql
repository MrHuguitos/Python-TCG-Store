USE `tcg_store`;

-- Item a:
-- Descrição: Lista os produtos cuja raridade seja Ultra Rara ('UR') ou Secreta ('SC'),
-- cujo valor unitário esteja entre R$ 80,00 e R$ 200,00 e que contenham a palavra
-- 'Dragão' no nome.
SELECT id, nome, raridade, valor_unitario, estoque
FROM produtos
WHERE raridade IN ('UR', 'SC')
  AND valor_unitario BETWEEN 80.00 AND 200.00
  AND nome LIKE '%Dragão%';

-- Item b:
-- Descrição: Calcula a quantidade total de unidades disponíveis em estoque dos produtos
-- das categorias 1 ou 2 que possuem estoque positivo e raridade diferente de 'NA'.
SELECT SUM(estoque) AS total_cartas_monstros_estoque
FROM produtos
WHERE id_categoria IN (1, 2)
  AND raridade <> 'NA'
  AND estoque > 0;

-- Item c: 
-- Descrição: Exibe o preço médio dos produtos por raridade, considerando apenas produtos
-- com estoque maior ou igual a 5 e valor unitário superior a R$ 30,00,
-- ordenados do maior preço médio para o menor.
SELECT raridade, ROUND(AVG(valor_unitario), 2) AS preco_medio
FROM produtos
WHERE estoque >= 5
  AND valor_unitario > 30.00
GROUP BY raridade
ORDER BY preco_medio DESC;

-- Item d:
-- Descrição: Lista os pedidos que possuem um valor total acumulado superior a R$ 200,00,
-- agrupando os itens por identificador do pedido.
SELECT id_pedido, SUM(quantidade * valor_unitario) AS valor_total_pedido
FROM itens_pedido
GROUP BY id_pedido
HAVING valor_total_pedido > 200.00;

-- Item e:
-- Descrição: Lista todos os produtos cadastrados juntamente com o nome da sua respectiva categoria
-- e o nome da edição a que pertencem.
SELECT p.nome AS produto, p.raridade, p.valor_unitario, c.nome AS categoria, e.nome AS edicao
FROM produtos p
INNER JOIN categorias c ON p.id_categoria = c.id
INNER JOIN edicoes e ON p.id_edicao = e.id;

-- Item f:
-- Descrição: Lista todos os clientes cadastrados e os identificadores/status de seus pedidos,
-- incluindo clientes que ainda não realizaram nenhum pedido na loja (exibindo NULL nas colunas do pedido).
SELECT c.id AS id_cliente, c.nome AS cliente, c.email, p.id AS id_pedido, p.dt_pedido, p.status
FROM clientes c
LEFT JOIN pedidos p ON c.id = p.id_cliente;

-- Item g:
-- Descrição: Lista todos os produtos do catálogo e os pedidos em que foram vendidos,
-- garantindo que produtos que nunca tiveram vendas registradas também apareçam no resultado.
SELECT ip.id_pedido, ip.quantidade, p.id AS id_produto, p.nome AS produto, p.estoque
FROM itens_pedido ip
RIGHT JOIN produtos p ON ip.id_produto = p.id;

-- Item h:
-- Descrição: Exibe o histórico detalhado de compras unindo clientes, pedidos e itens_pedido,
-- mostrando o nome do cliente, a data do pedido, o status e a quantidade de cada item comprado,
-- ordenado em ordem crescente pelo nome do cliente e pela data do pedido.
SELECT c.nome AS cliente, p.id AS id_pedido, p.dt_pedido, p.status, ip.id_produto, ip.quantidade, ip.valor_unitario
FROM clientes c
INNER JOIN pedidos p ON c.id = p.id_cliente
INNER JOIN itens_pedido ip ON p.id = ip.id_pedido
ORDER BY c.nome ASC, p.dt_pedido ASC;