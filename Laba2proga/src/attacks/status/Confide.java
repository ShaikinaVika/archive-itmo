package attacks.status;

import ru.ifmo.se.pokemon.*;

final public class Confide extends StatusMove {
    public Confide(){
        super(Type.NORMAL,0,100);
    }
    protected void applyOppEffects(Pokemon p) {
        p.setMod(Stat.SPECIAL_ATTACK, -1);
    }
    protected String describe(){
        return "использует Confide. понижает специальную атаку противника на 1";
    }
}
