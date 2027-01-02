const fs = require("node:fs");
const katex = require("katex");

const expressions = JSON.parse(fs.readFileSync(0, "utf8"));
const output = {};
for (const expression of expressions) {
  output[expression] = katex.renderToString(expression, {
    throwOnError: true,
    strict: "ignore",
    output: "html",
  });
}
process.stdout.write(JSON.stringify(output));
