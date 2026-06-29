package attacks.special;
import ru.ifmo.se.pokemon.*;

final public class ChargeBeam extends SpecialMove {
    boolean flag =true;
    public ChargeBeam(){
        super(Type.ELECTRIC,50,90);
    }
    protected void applySelfEffects(Pokemon p){
        Effect e = new Effect().chance(0.7).stat(Stat.SPECIAL_ATTACK, +1);
        flag = e.success();
        p.addEffect(e);
    }
    protected String describe(){
        if (flag) {
            return "использует Charge Beam и наносит урон. повышает свою специальную атаку на 1";
        }
        else {
            return "использует Charge Beam и наносит урон";
        }
    }
}
