package attacks.status;

import ru.ifmo.se.pokemon.*;

final public class Swagger extends StatusMove {
    public Swagger(){
        super(Type.NORMAL,0,85);
    }
    protected void applyOppEffects(Pokemon p) {
        Effect.confuse(p);
        p.setMod(Stat.ATTACK,+2);
    }
    protected String describe(){
        return "использует Swagger. дизориентирует противника и повышает его атаку на 2";
    }
}
