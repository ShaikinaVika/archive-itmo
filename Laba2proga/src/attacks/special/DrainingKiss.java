package attacks.special;
import ru.ifmo.se.pokemon.*;

final public class DrainingKiss extends SpecialMove{
    public DrainingKiss(){
        super(Type.FAIRY,50,100);
    }
    protected void applySelfDamage(Pokemon att, double damage){
        att.setMod(Stat.HP, -(int)Math.round(damage/4*3));
    }
    protected String describe(){
        return "использует Draining Kiss и наносит урон. повышает себе хп";
    }
}
