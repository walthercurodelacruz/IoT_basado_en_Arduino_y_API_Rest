-- phpMyAdmin SQL Dump
-- version 5.2.1deb3
-- https://www.phpmyadmin.net/
--
-- Servidor: localhost:3306
-- Tiempo de generación: 27-12-2025 a las 19:15:36
-- Versión del servidor: 8.0.44-0ubuntu0.24.04.1
-- Versión de PHP: 8.3.6

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de datos: `app_iot`
--

-- --------------------------------------------------------

--
-- Estructura de tabla para la tabla `pins`
--

CREATE TABLE `pins` (
  `pin_id` int NOT NULL,
  `pin_number` int NOT NULL,
  `name` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `state` enum('1','0') COLLATE utf8mb4_general_ci NOT NULL DEFAULT '0',
  `last_updated` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Volcado de datos para la tabla `pins`
--

INSERT INTO `pins` (`pin_id`, `pin_number`, `name`, `state`, `last_updated`) VALUES
(1, 2, 'Pin 2 - General', '0', '2025-12-15 07:27:30'),
(2, 3, 'Pin 3 - General', '0', '2025-12-15 07:27:34'),
(3, 4, 'Pin 4 - General', '0', '2025-12-15 07:27:26'),
(4, 5, 'Pin 5 - General', '0', '2025-12-15 07:27:42'),
(5, 6, 'Pin 6 - General', '0', '2025-12-15 07:27:50'),
(6, 7, 'Pin 7 - General', '0', '2025-12-15 07:24:40'),
(7, 8, 'Pin 8 - General', '0', '2025-12-15 07:27:07'),
(8, 9, 'Pin 9 - General', '0', '2025-12-15 07:20:43'),
(9, 10, 'Pin 10 - General', '0', '2025-12-14 11:34:41'),
(10, 11, 'Pin 11 - General', '0', '2025-12-15 07:26:41'),
(11, 12, 'Pin 12 - General', '0', '2025-12-14 11:34:45'),
(12, 13, 'Pin 13 - General', '0', '2025-12-15 06:24:46');

--
-- Índices para tablas volcadas
--

--
-- Indices de la tabla `pins`
--
ALTER TABLE `pins`
  ADD PRIMARY KEY (`pin_id`),
  ADD UNIQUE KEY `pin_number` (`pin_number`);

--
-- AUTO_INCREMENT de las tablas volcadas
--

--
-- AUTO_INCREMENT de la tabla `pins`
--
ALTER TABLE `pins`
  MODIFY `pin_id` int NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
