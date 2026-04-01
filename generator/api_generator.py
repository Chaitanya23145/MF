import os

def generate_api_project(tables, output_folder):
    project_name = "generated_api"
    project_path = os.path.join(output_folder, project_name)

    os.makedirs(project_path, exist_ok=True)
    os.makedirs(os.path.join(project_path, "routes"), exist_ok=True)
    os.makedirs(os.path.join(project_path, "models"), exist_ok=True)

    # package.json
    with open(os.path.join(project_path, "package.json"), "w") as f:
        f.write('''{
  "name": "generated-api",
  "version": "1.0.0",
  "main": "app.js",
  "dependencies": {
    "express": "^4.18.2",
    "mongoose": "^7.0.0",
    "jsonwebtoken": "^9.0.0",
    "swagger-ui-express": "^4.6.0"
  }
}''')

    # app.js
    with open(os.path.join(project_path, "app.js"), "w") as f:
        f.write('''const express = require('express');
const app = express();
app.use(express.json());

const swaggerUi = require('swagger-ui-express');
const swaggerDocument = require('./swagger.json');

app.use('/docs', swaggerUi.serve, swaggerUi.setup(swaggerDocument));

const routes = require('./routes');
app.use('/api', routes);

app.listen(3000, () => console.log("Server running"));
''')

    # routes index
    with open(os.path.join(project_path, "routes", "index.js"), "w") as f:
        f.write("const express = require('express');\nconst router = express.Router();\n")

        for table in tables:
            f.write(f"router.use('/{table}', require('./{table}'));\n")

        f.write("\nmodule.exports = router;")

    # generate routes per table
    for table, columns in tables.items():
        with open(os.path.join(project_path, "routes", f"{table}.js"), "w") as f:
            f.write(f'''const express = require('express');
const router = express.Router();

// CREATE
router.post('/', (req, res) => {{
    res.json({{ message: "Create {table}" }});
}});

// READ
router.get('/', (req, res) => {{
    res.json({{ message: "Get all {table}" }});
}});

// READ ONE
router.get('/:id', (req, res) => {{
    res.json({{ message: "Get one {table}" }});
}});

// UPDATE
router.put('/:id', (req, res) => {{
    res.json({{ message: "Update {table}" }});
}});

// DELETE
router.delete('/:id', (req, res) => {{
    res.json({{ message: "Delete {table}" }});
}});

module.exports = router;
''')

    # swagger.json
    with open(os.path.join(project_path, "swagger.json"), "w") as f:
        f.write('''{
  "openapi": "3.0.0",
  "info": {
    "title": "Generated API",
    "version": "1.0.0"
  },
  "paths": {}
}''')

    return project_path