-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Servidor: 127.0.0.1
-- Tiempo de generación: 13-04-2026 a las 20:33:04
-- Versión del servidor: 10.4.32-MariaDB
-- Versión de PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `empresaana`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `departamento`
--

CREATE TABLE `departamento` (
  `IdDepartamento` int(11) NOT NULL,
  `NombreArea` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `departamento`
--

INSERT INTO `departamento` (`IdDepartamento`, `NombreArea`) VALUES
(1, 'Recursos Humanos'),
(2, 'Sistemas'),
(3, 'Administracion'),
(4, 'Contabilidad'),
(5, 'Cafeteria'),
(8, 'Aseo'),
(9, 'produccion'),
(10, 'Red de medios');

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `empleados`
--

CREATE TABLE `empleados` (
  `IdEmpleado` int(11) NOT NULL,
  `DocumentoEmpleado` varchar(45) NOT NULL,
  `NombreEmpleado` varchar(45) NOT NULL,
  `ApellidoEmpleado` varchar(45) NOT NULL,
  `Cargo` varchar(45) NOT NULL,
  `SalarioB` decimal(10,2) NOT NULL,
  `HorasExtras` int(11) DEFAULT 0,
  `Bonificacion` decimal(10,2) DEFAULT 0.00,
  `Salud` decimal(10,2) DEFAULT NULL,
  `Pension` decimal(10,2) DEFAULT NULL,
  `SalarioNeto` decimal(10,2) DEFAULT NULL,
  `IdDepartamento` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `empleados`
--

INSERT INTO `empleados` (`IdEmpleado`, `DocumentoEmpleado`, `NombreEmpleado`, `ApellidoEmpleado`, `Cargo`, `SalarioB`, `HorasExtras`, `Bonificacion`, `Salud`, `Pension`, `SalarioNeto`, `IdDepartamento`) VALUES
(8, '1021676361', 'Ana Maria', 'Muñoz Ordoñez', 'Gerente', 6072000.00, 74, 2000000.00, 242880.00, 242880.00, 5586240.00, 2),
(9, '1033700239', 'Erik Sebastian', 'Espitia Garzon', 'Administrador', 4385000.00, 45, 750000.00, 175400.00, 175400.00, 4034200.00, 3),
(10, '1030571743', 'Sara Cristina', 'Arismendi Cely', 'Administrador', 3500000.00, 45, 400000.00, 161400.00, 161400.00, 3712200.00, 1),
(13, '1078969391', 'Luis Felipe', 'Guerrero', 'Jefe de taller', 2184000.00, 78, 150000.00, 87360.00, 87360.00, 2009280.00, 1),
(14, '1089141516', 'Celeste', 'Rios', 'Gerente', 5692000.00, 78, 450000.00, 227680.00, 227680.00, 5236640.00, 4);

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `usuarios`
--

CREATE TABLE `usuarios` (
  `IdUsuario` int(11) NOT NULL,
  `Usuario` varchar(50) NOT NULL,
  `Password` varchar(255) NOT NULL,
  `Rol` varchar(25) NOT NULL,
  `DocumentoEmpleado` varchar(45) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `usuarios`
--

INSERT INTO `usuarios` (`IdUsuario`, `Usuario`, `Password`, `Rol`, `DocumentoEmpleado`) VALUES
(1, 'Erik_0829', 'Sebitas0109', 'Empleado', '1033700239'),
(2, 'Maria_0102', 'Ana010922', 'administrador', '1021676361'),
(4, 'Celeste_5665', 'Celes2233', 'administrador', '1089141516'),
(5, 'Juan_0555', 'Sebastian4567', 'Empleado', '1078969391'),
(6, 'cris_2115', '141414', 'Empleado', '1030571743');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `departamento`
--
ALTER TABLE `departamento`
  ADD PRIMARY KEY (`IdDepartamento`);

--
-- Indices de la tabla `empleados`
--
ALTER TABLE `empleados`
  ADD PRIMARY KEY (`IdEmpleado`),
  ADD UNIQUE KEY `DocumentoEmpleado` (`DocumentoEmpleado`),
  ADD KEY `IdDepartamento` (`IdDepartamento`);

--
-- Indices de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD PRIMARY KEY (`IdUsuario`),
  ADD KEY `DocumentoEmpleado` (`DocumentoEmpleado`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `departamento`
--
ALTER TABLE `departamento`
  MODIFY `IdDepartamento` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=11;

--
-- AUTO_INCREMENT de la tabla `empleados`
--
ALTER TABLE `empleados`
  MODIFY `IdEmpleado` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=17;

--
-- AUTO_INCREMENT de la tabla `usuarios`
--
ALTER TABLE `usuarios`
  MODIFY `IdUsuario` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- Restricciones para tablas volcadas
--

--
-- Filtros para la tabla `empleados`
--
ALTER TABLE `empleados`
  ADD CONSTRAINT `empleados_ibfk_1` FOREIGN KEY (`IdDepartamento`) REFERENCES `departamento` (`IdDepartamento`);

--
-- Filtros para la tabla `usuarios`
--
ALTER TABLE `usuarios`
  ADD CONSTRAINT `usuarios_ibfk_1` FOREIGN KEY (`DocumentoEmpleado`) REFERENCES `empleados` (`DocumentoEmpleado`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
