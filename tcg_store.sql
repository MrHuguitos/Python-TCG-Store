-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema tcg_store
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema tcg_store
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `tcg_store` DEFAULT CHARACTER SET utf8 ;
USE `tcg_store` ;

-- -----------------------------------------------------
-- Table `tcg_store`.`clientes`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `tcg_store`.`clientes` (
  `id` VARCHAR(50) NOT NULL,
  `nome` VARCHAR(80) NOT NULL,
  `cpf_hash` VARCHAR(255) NOT NULL,
  `email` VARCHAR(254) NOT NULL,
  `senha_hash` VARCHAR(255) NOT NULL,
  `estado` CHAR(2) NULL,
  `cidade` VARCHAR(70) NULL,
  `rua` VARCHAR(70) NULL,
  `numero` VARCHAR(7) NULL,
  `dt_nascimento` DATE NULL,
  `dt_registro` DATE NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `cpf_UNIQUE` (`cpf_hash` ASC) VISIBLE,
  UNIQUE INDEX `email_UNIQUE` (`email` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `tcg_store`.`edicoes`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `tcg_store`.`edicoes` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nome` VARCHAR(50) NOT NULL,
  `dt_lancamento` DATE NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `nome_UNIQUE` (`nome` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `tcg_store`.`categorias`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `tcg_store`.`categorias` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nome` VARCHAR(50) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE INDEX `nome_UNIQUE` (`nome` ASC) VISIBLE)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `tcg_store`.`produtos`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `tcg_store`.`produtos` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `nome` VARCHAR(50) NOT NULL,
  `raridade` CHAR(2) NULL,
  `valor_unitario` DECIMAL(10,2) NOT NULL,
  `estoque` INT NOT NULL,
  `id_categoria` INT NOT NULL,
  `id_edicao` INT NOT NULL,
  PRIMARY KEY (`id`),
  INDEX `fk_fazparte_idx` (`id_edicao` ASC) VISIBLE,
  INDEX `fk_categorizado_idx` (`id_categoria` ASC) VISIBLE,
  CHECK (estoque > 0 AND valor_unitario > 0.00),
  CONSTRAINT `fk_fazparte`
    FOREIGN KEY (`id_edicao`)
    REFERENCES `tcg_store`.`edicoes` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_categorizado`
    FOREIGN KEY (`id_categoria`)
    REFERENCES `tcg_store`.`categorias` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `tcg_store`.`pedidos`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `tcg_store`.`pedidos` (
  `id` VARCHAR(50) NOT NULL,
  `dt_pedido` DATE NOT NULL,
  `status` VARCHAR(15) NOT NULL,
  `id_cliente` VARCHAR(50) NOT NULL,
  PRIMARY KEY (`id`),
  INDEX `fk_pede_idx` (`id_cliente` ASC) VISIBLE,
  CONSTRAINT `fk_pede`
    FOREIGN KEY (`id_cliente`)
    REFERENCES `tcg_store`.`clientes` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `tcg_store`.`itens_pedido`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `tcg_store`.`itens_pedido` (
  `id_pedido` VARCHAR(50) NOT NULL,
  `id_produto` INT NOT NULL,
  `quantidade` INT NOT NULL,
  `valor_unitario` DECIMAL(10,2) NOT NULL,
  PRIMARY KEY (`id_pedido`, `id_produto`),
  INDEX `fk_possui_idx` (`id_produto` ASC) VISIBLE,
  CHECK (quantidade > 0 AND valor_unitario > 0.00),
  CONSTRAINT `fk_compoe`
    FOREIGN KEY (`id_pedido`)
    REFERENCES `tcg_store`.`pedidos` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION,
  CONSTRAINT `fk_possui`
    FOREIGN KEY (`id_produto`)
    REFERENCES `tcg_store`.`produtos` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;

-- 1. Inserção de Clientes
INSERT INTO clientes (id, nome, cpf_hash, email, senha_hash, estado, cidade, rua, numero, dt_nascimento, dt_registro) VALUES
('CLI001', 'Yugi Mutou', 'hash_cpf_001', 'yugi.mutou@gmail.com', 'hash_senha_001', 'RN', 'Natal', 'Rua das Cartas', '100', '2000-06-04', '2026-01-10'),
('CLI002', 'Seto Kaiba', 'hash_cpf_002', 'seto.kaiba@kaibacorp.com', 'hash_senha_002', 'SP', 'São Paulo', 'Av. Paulista', '1500', '1998-10-25', '2026-01-15'),
('CLI003', 'Joey Wheeler', 'hash_cpf_003', 'joey.wheeler@gmail.com', 'hash_senha_003', 'RJ', 'Rio de Janeiro', 'Rua Copacabana', '45', '2001-01-25', '2026-02-02'),
('CLI004', 'Mai Valentine', 'hash_cpf_004', 'mai.valentine@hotmail.com', 'hash_senha_004', 'RN', 'Ceará-Mirim', 'Av. Enéas Reis', '210', '1999-11-20', '2026-03-12'),
('CLI005', 'Jaden Yuki', 'hash_cpf_005', 'jaden.yuki@gmail.com', 'hash_senha_005', 'PB', 'João Pessoa', 'Rua Tambaú', '88', '2002-08-31', '2026-04-05'),
('CLI006', 'Akiza Izinski', 'hash_cpf_006', 'akiza.izinski@outlook.com', 'hash_senha_006', 'PE', 'Recife', 'Av. Boa Viagem', '320', '2001-05-14', '2026-05-19'),
('CLI007', 'Maximillion Pegasus', 'hash_cpf_007', 'pegasus@industrialillusions.com', 'hash_senha_007', 'SP', 'Campinas', 'Rua Ilusões', '1', '1995-10-08', '2026-06-01');

-- 2. Inserção de Edições 
INSERT INTO edicoes (nome, dt_lancamento) VALUES
('Legend of Blue Eyes White Dragon', '2002-03-08'),
('Metal Raiders', '2002-06-26'),
('Spell Ruler', '2002-09-16'),
('Pharaohs Servant', '2002-10-20'),
('Invasion of Chaos', '2004-03-01'),
('Duelist Nexus', '2023-07-28');

-- 3. Inserção de Categorias
INSERT INTO categorias (nome) VALUES
('Monstro Normal'),
('Monstro de Efeito'),
('Monstro Fusão'),
('Card de Magia'),
('Card de Armadilha'),
('Booster Box');

-- 4. Inserção de Produtos
INSERT INTO produtos (nome, raridade, valor_unitario, estoque, id_categoria, id_edicao) VALUES
('Dragão Branco de Olhos Azuis', 'UR', 180.00, 12, 1, 1),
('Mago Negro', 'UR', 150.00, 15, 1, 1),
('Força Espelho', 'UR', 75.00, 20, 5, 2),
('Pote da Ganância', 'RA', 35.00, 30, 4, 1),
('Soldado do Lustro Negro - Enviado do Princípio', 'UR', 120.00, 8, 2, 5),
('Dragão Cavaleiro Gaia', 'SC', 95.00, 10, 3, 1),
('Exodia, o Proibido', 'UR', 250.00, 5, 2, 1),
('Booster Box Duelist Nexus (24 Pacotes)', 'NA', 420.00, 18, 6, 6);

-- 5. Inserção de Pedidos (6 registros)
INSERT INTO pedidos (id, dt_pedido, status, id_cliente) VALUES
('PED001', '2026-07-10', 'Entregue', 'CLI001'),
('PED002', '2026-07-15', 'Entregue', 'CLI002'),
('PED003', '2026-08-03', 'Enviado', 'CLI001'),
('PED004', '2026-09-12', 'Pago', 'CLI003'),
('PED005', '2026-10-20', 'Pendente', 'CLI004'),
('PED006', '2026-11-05', 'Cancelado', 'CLI005');

-- 6. Inserção de Itens de Pedido (10 registros)
INSERT INTO itens_pedido (id_pedido, id_produto, quantidade, valor_unitario) VALUES
('PED001', 2, 1, 150.00),
('PED001', 4, 2, 35.00),
('PED002', 1, 3, 180.00),
('PED002', 3, 1, 75.00),
('PED003', 5, 1, 120.00),
('PED003', 4, 1, 35.00),
('PED004', 6, 2, 95.00),
('PED005', 1, 1, 180.00),
('PED005', 2, 1, 150.00),
('PED006', 3, 2, 75.00);

DELIMITER //

-- Item i
-- Descrição: Lista os produtos disponíveis em estoque (estoque > 0) de uma determinada raridade cujo valor
-- unitário seja menor ou igual ao preço máximo informado, exibindo também o nome da edição, ordenados do maior para o menor preço.
CREATE PROCEDURE GetRarityByPrice(IN rarity CHAR(2), IN valorMaximo DECIMAL(10,2))
BEGIN
	SELECT p.nome AS produto, p.raridade, p.valor_unitario AS preco, p.estoque, e.nome AS edicao
    FROM produtos p
    INNER JOIN edicoes e ON p.id_edicao = e.id
    WHERE p.raridade = rarity AND p.valor_unitario <= valorMaximo AND p.estoque > 0
    ORDER BY p.valor_unitario DESC;
END //

-- Item j
-- Descrição: Recebe o identificador de um pedido (orderId), calcula a soma do valor total de todos
-- os seus itens na tabela itens_pedido e retorna um único valor decimal (ou 0.00 caso o pedido não possua itens).
CREATE FUNCTION sumOrderById(orderId VARCHAR(50)) 
RETURNS DECIMAL(10,2)
NOT DETERMINISTIC
READS SQL DATA
BEGIN
    DECLARE total DECIMAL(10,2);

    SELECT COALESCE(SUM(quantidade * valor_unitario), 0.00) INTO total
    FROM itens_pedido
    WHERE id_pedido = orderId;

    RETURN total;
END //

-- Item k
-- Descrição: aumenta ou aplica desconto no valor unitário de todos os produtos pertencentes a uma
-- edição específica com base no percentual informado, garantindo que o preço final nunca seja inferior a R$ 0,01.
CREATE PROCEDURE UpdatePriceEdition(IN edicao INT, IN percentual DECIMAL(5,1))
BEGIN
	IF percentual > -100.0 THEN
		UPDATE produtos p
		SET p.valor_unitario = GREATEST(0.01, ROUND(p.valor_unitario * (1 + (percentual / 100.0)), 2))
		WHERE p.id_edicao = edicao;
	END IF;
END //

-- Item l
-- Descrição: Gera um relatório de vendas agrupado por categoria dentro de um período informado (BETWEEN),
-- filtrando apenas pedidos confirmados com faturamento positivo, exibindo o total faturado,
-- a quantidade total de unidades vendidas e o preço médio unitário, ordenados do maior faturamento para o menor.
CREATE PROCEDURE ReportByPeriod(IN inicio DATE, IN fim DATE)
BEGIN
    SELECT c.nome AS categoria, COALESCE(SUM(ip.quantidade * ip.valor_unitario), 0.00) AS total_gasto, COALESCE(SUM(ip.quantidade), 0) AS total_vendidos, COALESCE(ROUND(AVG(ip.valor_unitario), 2), 0.00) AS media_valor
    FROM pedidos pdds
    INNER JOIN itens_pedido ip ON pdds.id = ip.id_pedido
    INNER JOIN produtos p ON p.id = ip.id_produto
    INNER JOIN categorias c ON p.id_categoria = c.id 
    WHERE pdds.dt_pedido BETWEEN inicio AND fim
    AND pdds.status IN ('Pago', 'Enviado', 'Entregue')
    GROUP BY c.nome
    HAVING total_gasto > 0
    ORDER BY total_gasto DESC;
END //

-- Item m
-- Descrição: Após a inserção de um novo registro na tabela itens_pedido, subtrai automaticamente
-- a quantidade vendida do estoque atual do respectivo produto na tabela produtos.
CREATE TRIGGER UpdateStock AFTER INSERT
ON itens_pedido
FOR EACH ROW
BEGIN
	UPDATE produtos 
    SET estoque = estoque - NEW.quantidade
	WHERE id = NEW.id_produto;
END //

-- Item n
-- Descrição: Antes de inserir um item na tabela itens_pedido, verifica se o produto possui estoque
-- suficiente para atender à quantidade solicitada; caso contrário, cancela a inserção e exibe uma mensagem de erro.
CREATE TRIGGER verificarQuantidade BEFORE INSERT
ON itens_pedido
FOR EACH ROW
BEGIN
	DECLARE quantidade_estoque INT;
    
	SELECT estoque INTO quantidade_estoque
    FROM produtos
	WHERE id = NEW.id_produto;
    
    IF quantidade_estoque < NEW.quantidade THEN
		SIGNAL SQLSTATE '45000'
		SET MESSAGE_TEXT = 'Estoque insuficiente para o produto selecionado.';
	END IF; 
END //

DELIMITER ;

SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;