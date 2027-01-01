// Las 20 paletas. Cada color sigue el orden de ROLES.
export const ROLES = ['muros', 'pared de acento', 'pared de la escalera', 'fachada', 'gabinetes', 'madera', 'sofá grande', 'cama de perro',
  'cojines', 'textiles', 'crema', 'detalles', 'sofá chico', 'macetas', 'acento', 'loseta del baño', 'loseta del baño 2', 'pelota', 'pelota 2', 'mesa del patio'];
const P = (id, nombre, idea, s, pared) => ({ id, nombre, idea, c: s.split(' '), pared }); // pared: color de muro propio (si no, sale de la pared de acento)
export const PALETAS = [
  P('salvia', 'Salvia y terracota', 'La propuesta final: fresca y cálida', '#EFE7DA #A3AB90 #B78269 #E9DDC7 #8C9779 #EBD5B6 #F3E6D2 #C39478 #B9795F #93A07F #F1E6D3 #CDA469 #97A286 #B56C49 #8F9A80 #A7AF95 #98A186 #C4714B #CF9A4B #D9A878'),
  P('azul', 'Azul y arena', 'Tranquila, con aire de playa', '#ECEAE4 #9DB0BC #C9A57E #E6E0D3 #657987 #EBD5B6 #EFE8DC #A9B7C0 #6F8CA0 #C9A57E #F1EBDF #3F5668 #7892A5 #E8E0D2 #6F8CA0 #9DB0BC #8CA1AF #6F8CA0 #C9A57E #D9A878'),
  P('tierra', 'Tierra y mostaza', 'Cálida, con aire de barro y sol', '#F2E6D3 #D8A98A #CDA27C #EFDCBF #9F6C59 #E6C9A2 #F4E8D3 #D2A05C #A5654F #CBA05C #F5E8D0 #7D7F52 #CF9B4C #A9553A #C98B4B #D8A98A #CB9778 #A9553A #D09A45 #CF9A68'),
  P('bosque', 'Verde bosque y nogal', 'Madera oscura y mucho carácter', '#E8E3D8 #6E8272 #8B6A50 #E3DBCB #36493E #8E7355 #E9E2D5 #8C8478 #9A5A3C #4F6656 #EDE6D9 #B08A5A #52695A #E4DCCD #4F6656 #6E8272 #60745F #9A5A3C #B08A5A #8E7355'),
  P('nordico', 'Nórdico gris y carbón', 'Neutra, luminosa y sobria', '#F1F0EC #C9C8C2 #B7B1A6 #ECEAE4 #46484A #EBD5B6 #EDEBE6 #9A9A95 #3A3C3E #B9B6AE #F3F0EA #C9A57E #85878A #46484A #8E8E8A #E0DFD9 #D3D2CB #3A3C3E #C9A57E #D9A878', '#A9ACAD'),
  P('lavanda', 'Lavanda y miel', 'Suave, con toques dorados', '#F0ECEE #B9AFC9 #CBB3C0 #E9E4E6 #8D82A6 #E8CFA6 #F3EDE6 #B9AFC9 #8D82A6 #D3A650 #F4EEE6 #C58FA0 #A79CC0 #E8E0D8 #8D82A6 #C7BFD4 #B7AEC8 #8D82A6 #D3A650 #D9A878'),
  P('vino', 'Rosa palo y vino', 'Elegante y acogedora', '#F3E9E4 #D6B0A8 #A56A6C #F0E2DA #743D47 #D9B48C #F5EBE3 #D6B0A8 #A56A6C #D6B0A8 #F5EBE3 #C99A5B #BE8C88 #C98B7E #A56A6C #E0BFB8 #D3ADA6 #743D47 #C99A5B #C99A6E'),
  P('talavera', 'Talavera', 'Azul cobalto y amarillo, muy mexicana', '#F5F1E6 #E3C274 #456CA3 #EFDDB4 #36588F #D9B07C #F5EEDF #7F9FC8 #36588F #DDB352 #F5EEDF #CC7448 #D8AC50 #36588F #DDB352 #4F78B4 #6A8FC4 #36588F #DDB352 #CF9A68'),
  P('petroleo', 'Petróleo y cobre', 'Profunda y contemporánea', '#EDEBE4 #7FA19E #B67E5A #E6E1D4 #2A5C5E #C99C6B #EEE9DE #7FA19E #B67E5A #3A7775 #F1EBDE #D3A56C #3A7775 #B67E5A #7FA19E #7FA19E #6C918E #B67E5A #D3A56C #C48F62'),
  P('durazno', 'Durazno y olivo', 'Alegre y muy luminosa', '#F8EBDD #EDBD9F #E2A283 #F6DFC6 #7C8156 #E8CDA2 #F7ECDC #EDBD9F #DC9072 #7C8156 #F7ECDC #DFBD6C #A3A676 #DC9072 #A3A676 #F0CBB1 #E7B89B #DC9072 #DFBD6C #D9A878'),
  P('cafe', 'Café con leche', 'Tonos tostados, un solo color en capas', '#F3ECE1 #C7AC8E #A98565 #EADFCD #6B4C3A #B98F68 #EFE5D6 #B89A7C #8A5F44 #D2B48F #F3EADC #C08B4A #A07C5E #8A5F44 #B89A7C #D9C6AE #CBB497 #6B4C3A #C08B4A #B98F68'),
  P('rosamex', 'Rosa mexicano', 'Viva, con turquesa y amarillo', '#F8F1EA #E3A0B8 #CC4A82 #F2C9CF #2E8580 #E0B98A #F6ECE2 #E3A0B8 #CC4A82 #F0B04A #F7EDE2 #F0B04A #3F9A94 #CC4A82 #E07A3E #8CC4BE #74B2AC #CC4A82 #F0B04A #D59F6C'),
  P('menta', 'Menta y limón', 'Fresca, con sensación de limpio', '#F4F5EC #B5D6C2 #E9D98A #EAF0E0 #6FA58C #EBD5B6 #F3F0E4 #B5D6C2 #E3C94F #8FC0A8 #F4F1E4 #E3C94F #8FC0A8 #F2EFE4 #6FA58C #C6E0D0 #B5D2C2 #E3C94F #6FA58C #D9A878'),
  P('coral', 'Coral y mar', 'Azul de mar con toques de coral', '#F7EFE8 #8FC1C9 #EE8672 #F3E3D6 #2B6C82 #E6C79C #F4ECE0 #F0A592 #EE8672 #4F9DAE #F5EDE2 #F2C46D #5DA3B2 #EE8672 #F0A592 #A5CFD4 #8FBFC6 #EE8672 #F2C46D #D9A878'),
  P('noche', 'Azul noche y latón', 'Oscura y elegante, como de hotel', '#E9E7E1 #2F4058 #4A5D78 #DDDCD6 #1F2D42 #9C7650 #E4E1D9 #8694A6 #B8893F #3C5070 #EBE7DD #C79A4B #34496A #DCD8CE #5B6F8C #6F84A0 #5F7490 #C79A4B #34496A #A87F57'),
  P('japandi', 'Japandi', 'Madera clara, lino y toques negros', '#EFEAE1 #D5CBBB #9B9384 #E6DFD2 #C9B192 #D9BD95 #E8E1D5 #B7AC9B #3B3A36 #A9A18F #EFE9DE #3B3A36 #8C8879 #3B3A36 #9B9384 #CFC7B8 #BFB6A6 #3B3A36 #C9B192 #C9A57E', '#C4B8A4'),
  P('calabaza', 'Calabaza y ciruela', 'Intensa, para tardes de otoño', '#F3EADF #D98A4E #6A4560 #EFDFCB #57394F #CF9E69 #F1E7DA #B088A2 #D98A4E #8B5F7F #F3E9DB #E0A94E #7A5570 #D98A4E #8B5F7F #C7A9BC #B595AB #D98A4E #7A5570 #CF9A68'),
  P('cielo', 'Cielo y vainilla', 'La más clara, se siente amplia', '#F3F6F8 #BBD4E6 #D8E4EC #E8EEF1 #9DBED6 #EAD9BE #F1F2F1 #C9DCE9 #7FA9C9 #F2D9A0 #F4F3EE #F0C987 #A9C6DB #F6F4EF #7FA9C9 #CFE0EB #BDD3E1 #7FA9C9 #F0C987 #E0B98C'),
  P('ladrillo', 'Ladrillo y negro', 'Estilo industrial, sin ser fría', '#EDE8E1 #B5533C #8C4636 #DFD7CC #26282A #A9794F #D9D3C8 #8D8880 #B5533C #5A5E60 #E9E3D9 #C98F4A #55595B #2C2E30 #B5533C #B8B2A8 #A7A198 #B5533C #C98F4A #A9794F'),
  P('picado', 'Papel picado', 'La más alegre: todos los colores de fiesta', '#F8F0E0 #F2B63C #D8483E #F4D79A #1E7A6A #D9A86E #F7EDDC #E8799A #D8483E #2F5FA8 #F7EDDC #F2B63C #E8799A #2F5FA8 #D8483E #F0CF7C #68B0A2 #2F5FA8 #F2B63C #CF9A68'),
];
// Lo que se puede cambiar en "Tu paleta" y a qué colores afecta
export const EDITABLES = [['Muros', [0]], ['Pared de acento', [1, 14, 15, 16]], ['Pared de la escalera', [2]], ['Fachada', [3]], ['Gabinetes', [4]], ['Madera', [5, 19]],
  ['Sofá grande', [6]], ['Sofá chico', [12]], ['Cojines', [8, 17]], ['Textiles', [9]], ['Detalles', [11, 18]], ['Macetas', [13]]];
