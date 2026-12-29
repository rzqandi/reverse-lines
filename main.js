a=''+require('fs').readFileSync(process.argv[2]);a=a.split`
`;a.at(-1)||a.pop();a.length&&console.log(a.reverse().join`
`)