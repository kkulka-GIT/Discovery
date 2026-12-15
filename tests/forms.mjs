import {readFileSync, readdirSync} from 'node:fs';
import {strict as assert} from 'node:assert';
import {parse} from 'yaml';

let count=0;
for (const kind of ['ISSUE_TEMPLATE','DISCUSSION_TEMPLATE','workflows']) {
  const dir='.github/'+kind+'/';
  for (const file of readdirSync(dir).filter(x=>/\.ya?ml$/.test(x))) {
    const data=parse(readFileSync(dir+file,'utf8'));
    if (kind==='workflows') {
      assert(data.on && data.jobs);
      assert(!('schedule' in data.on || 'pull_request_target' in data.on));
      continue;
    }
    if (file==='config.yml') {
      assert.equal(data.blank_issues_enabled,true);
      assert.equal(data.contact_links[0].url,'https://github.com/kkulka-GIT/Discovery/discussions');
      continue;
    }
    if (kind==='ISSUE_TEMPLATE') assert(data.name && data.description);
    const ids=new Set();
    assert(data.title && data.body.length>=2);
    assert.equal(data.body[0].type,'markdown');
    for (const field of data.body.slice(1)) {
      assert.equal(field.type,'textarea');
      assert(/^[a-z0-9_-]+$/.test(field.id) && !ids.has(field.id));
      assert(field.attributes.label);
      ids.add(field.id);
    }
    assert.equal(data.body.filter(f=>f.validations?.required).length,1);
    count++;
  }
}
assert(count>=7);
console.log('YAML parsed. Checked',count,'community forms.');
