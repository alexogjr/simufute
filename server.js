const { engine } = require('express-handlebars');
const express = require('express');
const path = require('path');
const tabela = require('./scrapping/tabela.json');
const app = express();
const PORT = 3000;

app.engine('handlebars', engine());
app.set('view engine', 'handlebars');
app.use(express.static(path.join(__dirname, 'public'))); 
app.set('views', './views');

app.get('/', (req, res) => {
    res.render('home', { tabela: tabela });
});

// Start the server
app.listen(PORT, (error) => {
  if (error) {
    console.error('Error occurred, server cannot start:', error);
  } else {
    console.log(`Server is successfully running and listening on port ${PORT}`);
    console.log(`Access it at http://localhost:${PORT}`);
  }
});