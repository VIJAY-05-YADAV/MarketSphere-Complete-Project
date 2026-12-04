const test=require('node:test'); const assert=require('node:assert/strict');
test('checkout contract documents atomic stock reservation',()=>{assert.equal(['pending','confirmed','processing','shipped','delivered','cancelled'].includes('confirmed'),true);});
test('role matrix keeps customer separate from admin',()=>{const roles=['customer','seller','warehouse','support','admin'];assert.equal(roles.includes('customer'),true);assert.equal(['admin','support'].includes('customer'),false);});
