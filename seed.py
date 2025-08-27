from accounts.models import *
from dashboard.models import *
from django.contrib.auth.hashers import make_password

user = User.objects.create(email="james.w.spears@gmail.com", password=make_password("@ABC123xyz"))

cn1 = Condition.objects.create(name="Test Condition 1")
cn2 = Condition.objects.create(name="Test Condition 2")
cn3 = Condition.objects.create(name="Test Condition 3")

gt1 = Gate.objects.create(name="Test Gate 1")
gt1.conditions.add(cn1)
gt1.conditions.add(cn2)

gt2 = Gate.objects.create(name="Test Gate 2")
gt2.conditions.add(cn2)
gt2.conditions.add(cn3)

gt3 = Gate.objects.create(name="Test Gate 3")
gt3.conditions.add(cn1)
gt3.conditions.add(cn2)
gt3.conditions.add(cn3)

as1 = Asset.objects.create(name="Test Asset 1")
as2 = Asset.objects.create(name="Test Asset 2")
as3 = Asset.objects.create(name="Test Asset 3")

pj1 = Project.objects.create(name="Test Project 1")
pj1.assets.add(as1)
pj1.assets.add(as2)

pj2 = Project.objects.create(name="Test Project 2")
pj2.assets.add(as2)
pj2.assets.add(as3)

pj3 = Project.objects.create(name="Test Project 3")
pj3.assets.add(as1)
pj3.assets.add(as2)
pj3.assets.add(as3)

rl1 = Release.objects.create(name="Test Release 1")
rl1.projects.add(pj2)
rl1.projects.add(pj3)
rl1.gates.add(gt1)
rl1.gates.add(gt2)

rl2 = Release.objects.create(name="Test Release 2")
rl2.projects.add(pj2)
rl2.projects.add(pj3)
rl2.gates.add(gt1)
rl2.gates.add(gt2)
rl2.gates.add(gt3)

rl3 = Release.objects.create(name="Test Release 3")
rl3.projects.add(pj1)
rl3.projects.add(pj2)
rl3.projects.add(pj3)
rl3.gates.add(gt1)
rl3.gates.add(gt2)
rl3.gates.add(gt3)

ar1 = Artifact.objects.create(name="Test Artifact 1", asset=as1)
ar2 = Artifact.objects.create(name="Test Artifact 2", asset=as2)
ar3 = Artifact.objects.create(name="Test Artifact 3", asset=as3)