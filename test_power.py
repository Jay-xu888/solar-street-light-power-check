import unittest
from power import check, cases

class TestPower(unittest.TestCase):
    def test_schedule(self):
        a=next(cases())[2]
        for key,value in dict(night_Wh=150,average_W=18.75,nominal_Wh=512,available_Wh=409.6,
                              min_net_fraction=.87890625,reserve_Wh=-40.4,daily_balance_Wh=84).items():
            self.assertAlmostEqual(a[key],value)
    def test_shift(self):
        for ah,m,r in cases():
            self.assertAlmostEqual(r["reserve_Wh"],(62 if ah==50 else -40.4)-m)
            self.assertEqual(r["hours"],8)
    def test_label_only(self):
        a=check([(250,8)],ah=30,pv=80,label=250)
        self.assertEqual((a["ideal_ceiling_W"],a["constant_label_Wh"]),(48,2000))
    def test_errors(self):
        for args in [dict(net=1.2),dict(nights=1.1),dict(sun=-1),dict(ah=float("nan"))]:
            with self.assertRaises(ValueError):
                check([(10,8)],**args)
        for stages in [[],[(0,8)],[(1,25)],[(-1,1)]]:
            with self.assertRaises(ValueError):
                check(stages)
    def test_no_sun(self):
        self.assertEqual(check([(30,2)],sun=0)["daily_balance_Wh"],-60)

